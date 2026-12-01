"""Discovery (sitemaps -> product list) and refresh (product pages -> prices)."""

import time
from pathlib import Path

from . import config
from .db import start_run, finish_run, log_error, now_iso
from .fetch import PoliteClient, Blocked
from .parse import (parse_product, parse_sitemap, product_id_from_url,
                    ParseError, NotFound)

MAX_SAMPLES_PER_RUN = 5
STOP_AFTER_CONSECUTIVE_FAILURES = 25


def _save_sample(store_id: str, product_key: str, html: str, saved: list) -> str | None:
    """Keep a copy of a page we failed to parse, for the repair agent."""
    if len(saved) >= MAX_SAMPLES_PER_RUN:
        return None
    d = Path(config.REPORTS_DIR) / "samples" / store_id
    d.mkdir(parents=True, exist_ok=True)
    path = d / f"{time.strftime('%Y%m%d-%H%M')}-{product_key}.html"
    path.write_text(html[:400_000], encoding="utf-8")
    saved.append(str(path))
    return str(path)


# ---------------------------------------------------------------- discovery

def discover(conn, store: config.StoreConfig, client: PoliteClient | None = None) -> dict:
    """Read the store's sitemaps and register every product URL."""
    client = client or PoliteClient(store.delay_seconds)
    run_id = start_run(conn, store.id, "discover")
    counts = {"discovered": 0, "new_products": 0, "http_errors": 0, "parse_errors": 0}
    stopped = None
    ts = now_iso()
    known_before = conn.execute(
        "SELECT COUNT(*) FROM products WHERE store_id=?", (store.id,)).fetchone()[0]
    try:
        index = client.get(store.sitemap_index)
        if index.status != 200:
            raise ParseError(f"sitemap index returned {index.status}")
        maps = [u for u in parse_sitemap(index.text) if store.product_sitemap_marker in u]
        if not maps:
            raise ParseError("no product sitemaps found in sitemap index")
        seen = set()
        for sm in maps:
            res = client.get(sm)
            if res.status != 200:
                counts["http_errors"] += 1
                log_error(conn, run_id, None, sm, "http_error", f"status {res.status}")
                continue
            for url in parse_sitemap(res.text):
                path = url.split(store.base_url, 1)[-1]
                if any(path.startswith(p) for p in store.skip_prefixes):
                    continue
                pid = product_id_from_url(url)
                if not pid or pid in seen:
                    continue
                seen.add(pid)
                conn.execute(
                    "INSERT INTO products (store_id, store_product_id, url, first_seen, last_in_sitemap) "
                    "VALUES (?, ?, ?, ?, ?) "
                    "ON CONFLICT(store_id, store_product_id) DO UPDATE SET "
                    "url = excluded.url, last_in_sitemap = excluded.last_in_sitemap",
                    (store.id, pid, url, ts, ts),
                )
            conn.commit()
        counts["discovered"] = len(seen)
        counts["new_products"] = conn.execute(
            "SELECT COUNT(*) FROM products WHERE store_id=?", (store.id,)).fetchone()[0] - known_before
    except Blocked as e:
        stopped = f"blocked: {e}"
    except ParseError as e:
        counts["parse_errors"] += 1
        log_error(conn, run_id, None, store.sitemap_index, "parse_error", str(e))
        stopped = f"sitemap problem: {e}"
    finish_run(conn, run_id, counts, stopped)
    return {"run_id": run_id, **counts, "stopped_reason": stopped}


# ------------------------------------------------------------------ refresh

def _queue(conn, store_id: str, limit_inactive: int, full: bool):
    """Active products first (stalest first), then a slice of inactive ones."""
    if full:
        return conn.execute(
            "SELECT id, url, store_product_id FROM products WHERE store_id=? "
            "ORDER BY last_scraped IS NOT NULL, last_scraped", (store_id,)).fetchall()
    active = conn.execute(
        "SELECT id, url, store_product_id FROM products WHERE store_id=? AND active=1 "
        "ORDER BY last_scraped IS NOT NULL, last_scraped", (store_id,)).fetchall()
    inactive = conn.execute(
        "SELECT id, url, store_product_id FROM products WHERE store_id=? AND active=0 "
        "AND (last_scraped IS NULL OR last_scraped < datetime('now', ?)) "
        "ORDER BY last_scraped LIMIT ?",
        (store_id, f"-{config.INACTIVE_RECHECK_DAYS} days", limit_inactive)).fetchall()
    return list(active) + list(inactive)


def refresh(conn, store: config.StoreConfig, client: PoliteClient | None = None,
            full: bool = False, budget_seconds: int | None = None,
            clock=time.monotonic, limit: int | None = None) -> dict:
    """Visit product pages and record prices, within a time budget.

    full=True visits every known product (first run / weekly re-classification).
    """
    client = client or PoliteClient(store.delay_seconds)
    budget = budget_seconds if budget_seconds is not None else store.run_budget_seconds
    per_request = max(store.delay_seconds, 0.5)
    inactive_slots = int(budget / per_request * config.INACTIVE_BUDGET_SHARE)
    queue = _queue(conn, store.id, inactive_slots, full)
    if limit is not None:
        queue = queue[:limit]          # quick test runs

    run_id = start_run(conn, store.id, "refresh")
    counts = {"attempted": 0, "ok": 0, "not_found": 0, "parse_errors": 0,
              "http_errors": 0, "blocked": 0}
    stopped, samples, consecutive_fail = None, [], 0
    t0 = clock()

    for row in queue:
        if clock() - t0 > budget:
            stopped = "time budget used up"
            break
        counts["attempted"] += 1
        ts = now_iso()
        try:
            res = client.get(row["url"])
        except Blocked as e:
            counts["blocked"] += 1
            log_error(conn, run_id, row["id"], row["url"], "blocked", str(e))
            stopped = f"blocked: {e}"
            break

        status = "ok"
        if res.status == 404:
            status = "not_found"
        elif res.status != 200:
            status = "http_error"
            counts["http_errors"] += 1
            log_error(conn, run_id, row["id"], row["url"], "http_error", f"status {res.status}")
        else:
            try:
                p = parse_product(res.text)
                active = int(p["price"] > config.PLACEHOLDER_PRICE_MAX and p["in_stock"] != 0)
                conn.execute(
                    "UPDATE products SET name=?, brand=?, category=?, parent_category=?, "
                    "barcode=?, model_hint=?, image_url=?, active=? WHERE id=?",
                    (p["name"], p["brand"], p["category"], p["parent_category"],
                     p["barcode"], p["model_hint"], p["image_url"], active, row["id"]))
                conn.execute(
                    "INSERT INTO observations (product_id, observed_at, price, previous_price, in_stock) "
                    "VALUES (?, ?, ?, ?, ?)",
                    (row["id"], ts, p["price"], p["previous_price"], p["in_stock"]))
                counts["ok"] += 1
            except NotFound:
                status = "not_found"
            except ParseError as e:
                status = "parse_error"
                counts["parse_errors"] += 1
                sample = _save_sample(store.id, row["store_product_id"], res.text, samples)
                log_error(conn, run_id, row["id"], row["url"], "parse_error", str(e), sample)

        if status == "not_found":
            counts["not_found"] += 1
            conn.execute("UPDATE products SET active=0 WHERE id=?", (row["id"],))
        conn.execute("UPDATE products SET last_scraped=?, last_status=? WHERE id=?",
                     (ts, status, row["id"]))

        consecutive_fail = 0 if status in ("ok", "not_found") else consecutive_fail + 1
        if counts["attempted"] % 50 == 0:
            conn.commit()
        if consecutive_fail >= STOP_AFTER_CONSECUTIVE_FAILURES:
            stopped = f"{consecutive_fail} failures in a row; the site probably changed"
            break

    conn.commit()
    finish_run(conn, run_id, counts, stopped)
    return {"run_id": run_id, **counts, "queued": len(queue), "stopped_reason": stopped}
