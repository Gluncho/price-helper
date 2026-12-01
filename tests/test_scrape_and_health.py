from pathlib import Path

from pricewatch import config
from pricewatch.health import run_health
from pricewatch.scrape import discover, refresh
from .conftest import (ZOOMMER_DISCOUNTED, ELITE_PLAIN, CLOUDFLARE_BLOCK,
                       product_page, sitemap_index, urlset)

Z = config.STORES["zoommer"]
P1 = "https://zoommer.ge/mobiluri-telefonebi/google-pixel-11-p54361"
P2 = "https://zoommer.ge/it/some-cable-p5504"
P_GONE = "https://zoommer.ge/it/old-thing-p999"


def base_routes():
    return {
        Z.sitemap_index: (200, sitemap_index([
            "https://zoommer.ge/sitemap/products/phones-c855.xml",
            "https://zoommer.ge/sitemap/category/phones-c855.xml",  # not a product map
        ])),
        "https://zoommer.ge/sitemap/products/phones-c855.xml": (200, urlset([
            P1, P2, P_GONE,
            "https://zoommer.ge/en/mobile-phones/google-pixel-11-p54361",  # English duplicate
        ])),
        P1: (200, product_page(ZOOMMER_DISCOUNTED)),
        P2: (200, product_page({**ELITE_PLAIN, "id": 5504})),
        P_GONE: (404, "gone"),
    }


def test_discover_registers_georgian_urls_only(conn, client_for):
    client, session = client_for(base_routes())
    out = discover(conn, Z, client)
    assert out["discovered"] == 3 and out["new_products"] == 3
    assert "https://zoommer.ge/sitemap/category/phones-c855.xml" not in session.calls
    # Running again finds nothing new
    client, _ = client_for(base_routes())
    assert discover(conn, Z, client)["new_products"] == 0


def test_refresh_records_prices_and_marks_gone(conn, client_for):
    client, _ = client_for(base_routes())
    discover(conn, Z, client)
    out = refresh(conn, Z, client, budget_seconds=3600)
    assert out["ok"] == 2 and out["not_found"] == 1 and out["stopped_reason"] is None
    obs = conn.execute("SELECT price, previous_price FROM observations ORDER BY price DESC").fetchall()
    assert [tuple(o) for o in obs] == [(2199, 2499), (249.99, None)]
    gone = conn.execute("SELECT active, last_status FROM products WHERE store_product_id='999'").fetchone()
    assert tuple(gone) == (0, "not_found")


def test_healthy_run_reports_ok(conn, client_for):
    for s in ("alta", "elite"):           # only check zoommer here
        config.STORES  # noqa
    client, _ = client_for(base_routes())
    discover(conn, Z, client)
    refresh(conn, Z, client, budget_seconds=3600)
    report = run_health(conn, ["zoommer"])
    assert report["level"] == "ok", report
    assert Path(config.REPORTS_DIR, "health", "latest.json").exists()


def test_block_stops_run_and_is_critical(conn, client_for):
    routes = base_routes()
    client, _ = client_for(routes)
    discover(conn, Z, client)
    routes[P1] = (403, CLOUDFLARE_BLOCK)
    routes[P2] = (200, product_page(ELITE_PLAIN))
    client, session = client_for(routes)
    out = refresh(conn, Z, client, budget_seconds=3600)
    assert out["blocked"] == 1 and out["stopped_reason"].startswith("blocked")
    assert out["attempted"] == 1                       # stopped immediately, no hammering
    report = run_health(conn, ["zoommer"])
    codes = {i["code"] for i in report["stores"][0]["issues"]}
    assert report["level"] == "critical" and "blocked" in codes


def test_site_redesign_saves_samples_and_is_critical(conn, client_for):
    routes = base_routes()
    client, _ = client_for(routes)
    discover(conn, Z, client)
    routes[P1] = (200, "<html><body>new design, no data</body></html>")
    routes[P2] = (200, "<html><body>new design, no data</body></html>")
    client, _ = client_for(routes)
    refresh(conn, Z, client, budget_seconds=3600)
    report = run_health(conn, ["zoommer"])
    s = report["stores"][0]
    assert s["level"] == "critical"
    assert {"parse_errors", "low_success"} <= {i["code"] for i in s["issues"]}
    samples = [e["sample_path"] for e in s["error_samples"] if e["sample_path"]]
    assert samples and Path(samples[0]).exists()


def test_price_jump_warning(conn, client_for):
    routes = base_routes()
    client, _ = client_for(routes)
    discover(conn, Z, client)
    refresh(conn, Z, client, budget_seconds=3600)
    # Next snapshot: price parsed 100x too high (e.g. tetri instead of lari)
    routes[P1] = (200, product_page({**ZOOMMER_DISCOUNTED, "price": 219900, "previousPrice": None}))
    client, _ = client_for(routes)
    conn.execute("UPDATE products SET active=1")
    refresh(conn, Z, client, budget_seconds=3600)
    report = run_health(conn, ["zoommer"])
    assert "price_jumps" in {i["code"] for i in report["stores"][0]["issues"]}


def test_time_budget_is_respected(conn, client_for):
    client, _ = client_for(base_routes())
    discover(conn, Z, client)
    ticks = iter(range(0, 10_000, 100))
    out = refresh(conn, Z, client, budget_seconds=150, clock=lambda: next(ticks))
    assert out["stopped_reason"] == "time budget used up"
    assert out["attempted"] < 3


def test_no_runs_is_critical(conn):
    assert run_health(conn, ["elite"], write=False)["level"] == "critical"


def test_blocked_sitemap_counts_as_blocked(conn, client_for):
    client, _ = client_for({Z.sitemap_index: (403, CLOUDFLARE_BLOCK)})
    out = discover(conn, Z, client)
    assert out["stopped_reason"].startswith("blocked")
    refresh(conn, Z, client, budget_seconds=60)
    codes = {i["code"] for i in run_health(conn, ["zoommer"])["stores"][0]["issues"]}
    assert "blocked" in codes and "discover_failed" not in codes
