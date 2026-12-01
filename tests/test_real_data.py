"""End-to-end run on real product data from all three stores (fetched 2026-12-01).

Everything except the network itself is the production code path:
sitemap discovery -> product pages -> parser -> database -> health -> lookup.
"""

import json
from pathlib import Path

from pricewatch import config
from pricewatch.health import run_health
from pricewatch.lookup import search, price_history, find_product
from pricewatch.scrape import discover, refresh
from .conftest import next_page, sitemap_index, urlset

REAL = json.loads((Path(__file__).parent / "fixtures" / "real_2026-12-01.json").read_text("utf-8"))


def routes_for(store_id):
    cfg, data = config.STORES[store_id], REAL[store_id]
    urls = data.get("sitemap_urls") or list(data["products"])
    routes = {
        cfg.sitemap_index: (200, sitemap_index(data["sitemap_index"])),
        data["sitemap"]: (200, urlset(urls)),
    }
    for url, product in data["products"].items():
        routes[url] = (200, next_page({"initialProductData": {"product": product},
                                       "initialSharePageData": {}}, page=data["page_type"]))
    return routes


def test_ten_real_products_end_to_end(conn, client_for):
    for sid in ("zoommer", "alta", "elite"):
        client, session = client_for(routes_for(sid))
        d = discover(conn, config.STORES[sid], client)
        assert d["discovered"] == len(REAL[sid]["products"]) and d["stopped_reason"] is None
        r = refresh(conn, config.STORES[sid], client, budget_seconds=3600)
        assert r["ok"] == len(REAL[sid]["products"]), (sid, r)
        # never touched English duplicates or category sitemaps
        assert not any("/en/" in u or "/sitemap/category/" in u for u in session.calls)

    assert conn.execute("SELECT COUNT(*) FROM observations").fetchone()[0] == 10

    # Discount claims parsed from real pages
    def obs(url):
        p = find_product(conn, url)
        return conn.execute("SELECT price, previous_price, in_stock FROM observations "
                            "WHERE product_id=?", (p["id"],)).fetchone()
    assert tuple(obs("https://zoommer.ge/nintendo/dobe-switch-2-charging-dock-tns-3171-black-p52817")) == (45, 69, 1)
    assert tuple(obs("https://alta.ge/televizori/sony-bravia-7-ii-75-190-cm-k-75xr70m2-p52662")) == (7199, 8999, 1)
    assert tuple(obs("https://ee.ge/kompiuterebi-da-geimingi/logitech-g435-lightspeed-white-l981-001074-p5038")) == (319.99, 399.99, 1)
    # Elite out-of-stock items are recorded but marked inactive
    honor = find_product(conn, "https://ee.ge/televizorebi-da-audio-motsyobilobebi/honor-x6-white-5503abbg-p6495")
    assert honor["active"] == 0 and tuple(obs(honor["url"])) == (20, 69.99, 0)
    # Elite keeps the model code for later cross-store matching
    assert find_product(conn, "5038", "elite")["model_hint"] == "G435 LightSpeed White/L981-001074"

    report = run_health(conn)
    assert report["level"] == "ok", json.dumps(report, ensure_ascii=False, indent=1)
    assert report["totals"]["active_products"] == 8

    assert [r["store_id"] for r in search(conn, "switch 2 dobe")] == ["zoommer"] * 3
    assert price_history(conn, honor["id"])[0]["price"] == 20


def test_limit_for_quick_test_runs(conn, client_for):
    client, session = client_for(routes_for("alta"))
    discover(conn, config.STORES["alta"], client)
    r = refresh(conn, config.STORES["alta"], client, budget_seconds=3600, limit=2)
    assert r["attempted"] == 2 and r["ok"] == 2
