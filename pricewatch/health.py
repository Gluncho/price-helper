"""Health checks after each run. Plain code: no AI needed to notice problems.

Writes reports/health/latest.json and reports/health/YYYY-MM-DD.md, and
returns an overall level: ok | warn | critical. The daily repair agent reads
latest.json and only acts when the level is not "ok".
"""

import json
from datetime import datetime, timezone
from pathlib import Path

from . import config

MAX_HOURS_SINCE_REFRESH = 14     # runs are twice a day
MIN_SUCCESS_RATE = 0.90
MAX_PARSE_ERROR_RATE = 0.02
MAX_COUNT_DROP = 0.30            # vs. the previous refresh run
PRICE_JUMP_RATIO = 0.5           # a >50% move between two snapshots
MAX_JUMP_SHARE = 0.02
MAX_SITEMAP_DROP = 0.20


def _hours_since(iso: str) -> float:
    t = datetime.fromisoformat(iso)
    return (datetime.now(timezone.utc) - t).total_seconds() / 3600


def check_store(conn, store_id: str) -> dict:
    issues = []

    def add(level, code, message, **extra):
        issues.append({"level": level, "code": code, "message": message, **extra})

    runs = conn.execute(
        "SELECT * FROM runs WHERE store_id=? AND kind='refresh' AND finished_at IS NOT NULL "
        "ORDER BY id DESC LIMIT 2", (store_id,)).fetchall()
    if not runs:
        add("critical", "no_runs", "No finished refresh run yet.")
        return {"store": store_id, "level": "critical", "issues": issues}
    last = runs[0]
    summary = {k: last[k] for k in last.keys()}

    if _hours_since(last["finished_at"]) > MAX_HOURS_SINCE_REFRESH:
        add("critical", "stale", f"Last refresh finished {last['finished_at']}, over "
            f"{MAX_HOURS_SINCE_REFRESH}h ago. Is cron running?")

    if last["blocked"]:
        add("critical", "blocked", "The store refused our requests (403/429/challenge). "
            "Do not try to get around this; a human must decide.",
            stopped_reason=last["stopped_reason"])

    attempted = last["attempted"] or 0
    if attempted:
        good = (last["ok"] or 0) + (last["not_found"] or 0)
        rate = good / attempted
        if rate < MIN_SUCCESS_RATE:
            add("critical", "low_success", f"Only {rate:.0%} of {attempted} pages worked.")
        perr = (last["parse_errors"] or 0) / attempted
        if perr > MAX_PARSE_ERROR_RATE:
            add("critical" if perr > 0.2 else "warn", "parse_errors",
                f"{last['parse_errors']} parse errors ({perr:.1%}). The page format may have changed.")
    else:
        add("critical", "empty_run", "The last refresh attempted 0 products.")

    if last["stopped_reason"] and not last["blocked"] and last["stopped_reason"] != "time budget used up":
        add("critical", "stopped_early", f"Run stopped early: {last['stopped_reason']}")

    if len(runs) == 2 and runs[1]["ok"]:
        drop = 1 - (last["ok"] or 0) / runs[1]["ok"]
        if drop > MAX_COUNT_DROP:
            add("warn", "count_drop", f"Products read fell {drop:.0%} vs. the previous run "
                f"({runs[1]['ok']} -> {last['ok']}).")

    # Sitemap size vs. the previous discovery
    disc = conn.execute(
        "SELECT discovered, stopped_reason FROM runs WHERE store_id=? AND kind='discover' "
        "AND finished_at IS NOT NULL ORDER BY id DESC LIMIT 2", (store_id,)).fetchall()
    if disc and disc[0]["stopped_reason"]:
        if disc[0]["stopped_reason"].startswith("blocked"):
            add("critical", "blocked", "The store refused our sitemap requests "
                f"({disc[0]['stopped_reason']}). Do not try to get around this; a human must decide.")
        else:
            add("critical", "discover_failed", f"Sitemap discovery failed: {disc[0]['stopped_reason']}")
    if len(disc) == 2 and disc[1]["discovered"]:
        d = 1 - (disc[0]["discovered"] or 0) / disc[1]["discovered"]
        if d > MAX_SITEMAP_DROP:
            add("warn", "sitemap_drop", f"Sitemap product count fell {d:.0%}.")

    # Suspicious price jumps: compare each product's two latest observations
    jumps = conn.execute(
        """
        WITH ranked AS (
          SELECT o.product_id, o.price, o.observed_at,
                 ROW_NUMBER() OVER (PARTITION BY o.product_id ORDER BY o.observed_at DESC) rn
          FROM observations o JOIN products p ON p.id = o.product_id
          WHERE p.store_id = ? AND o.observed_at >= datetime('now', '-3 days')
        )
        SELECT a.product_id, b.price AS before, a.price AS after, p.url
        FROM ranked a JOIN ranked b ON a.product_id = b.product_id AND a.rn = 1 AND b.rn = 2
        JOIN products p ON p.id = a.product_id
        WHERE b.price > ? AND ABS(a.price - b.price) / b.price > ?
        """, (store_id, config.PLACEHOLDER_PRICE_MAX, PRICE_JUMP_RATIO)).fetchall()
    ok = last["ok"] or 0
    if ok and len(jumps) / ok > MAX_JUMP_SHARE:
        add("warn", "price_jumps", f"{len(jumps)} products moved more than "
            f"{PRICE_JUMP_RATIO:.0%} since the previous snapshot. Possible parsing bug "
            "(wrong field, currency, or decimals).",
            examples=[dict(j) for j in jumps[:5]])

    errors = conn.execute(
        "SELECT kind, url, detail, sample_path FROM run_errors WHERE run_id=? LIMIT 10",
        (last["id"],)).fetchall()

    level = "ok"
    if any(i["level"] == "critical" for i in issues):
        level = "critical"
    elif issues:
        level = "warn"
    return {"store": store_id, "level": level, "last_run": summary,
            "issues": issues, "error_samples": [dict(e) for e in errors]}


def run_health(conn, store_ids=None, write=True) -> dict:
    store_ids = store_ids or list(config.STORES)
    stores = [check_store(conn, s) for s in store_ids]
    order = {"ok": 0, "warn": 1, "critical": 2}
    overall = max((s["level"] for s in stores), key=order.get, default="ok")
    report = {
        "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "level": overall,
        "stores": stores,
        "totals": {
            "products": conn.execute("SELECT COUNT(*) FROM products").fetchone()[0],
            "active_products": conn.execute("SELECT COUNT(*) FROM products WHERE active=1").fetchone()[0],
            "observations": conn.execute("SELECT COUNT(*) FROM observations").fetchone()[0],
            "days_of_history": conn.execute(
                "SELECT CAST(julianday(MAX(observed_at)) - julianday(MIN(observed_at)) AS INT) "
                "FROM observations").fetchone()[0] or 0,
        },
    }
    if write:
        d = Path(config.REPORTS_DIR) / "health"
        d.mkdir(parents=True, exist_ok=True)
        (d / "latest.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        (d / f"{report['generated_at'][:10]}.md").write_text(to_markdown(report), encoding="utf-8")
    return report


def to_markdown(report: dict) -> str:
    t = report["totals"]
    lines = [f"# Health {report['generated_at'][:16]} UTC: {report['level'].upper()}", "",
             f"{t['products']} products known, {t['active_products']} active, "
             f"{t['observations']} price snapshots, {t['days_of_history']} days of history.", ""]
    for s in report["stores"]:
        r = s.get("last_run") or {}
        lines.append(f"## {s['store']}: {s['level']}")
        if r:
            lines.append(f"Last refresh: {r.get('ok')} ok / {r.get('attempted')} tried, "
                         f"{r.get('not_found')} gone, {r.get('parse_errors')} parse errors, "
                         f"{r.get('http_errors')} HTTP errors. Ended: {r.get('finished_at')}.")
        for i in s["issues"]:
            lines.append(f"- **{i['level']}** `{i['code']}`: {i['message']}")
        lines.append("")
    return "\n".join(lines)
