from pricewatch.__main__ import main
from pricewatch.lookup import find_product, search, price_history


def seed(conn):
    conn.execute("INSERT INTO products (id, store_id, store_product_id, url, name, first_seen, active) "
                 "VALUES (1, 'zoommer', '54361', 'https://zoommer.ge/a/google-pixel-11-p54361', "
                 "'Google Pixel 11 5G 12/256GB Green', '2026-11-01', 1)")
    conn.execute("INSERT INTO products (id, store_id, store_product_id, url, name, first_seen, active) "
                 "VALUES (2, 'alta', '777', 'https://alta.ge/x/google-pixel-11-p777', "
                 "'Google Pixel 11 12/256 Green', '2026-11-01', 1)")
    obs = [  # zoommer: 2499 twice, then a "sale" to 2199 from 2499
        (1, "2026-11-01T05:30:00+00:00", 2499, None, 1),
        (1, "2026-11-01T17:30:00+00:00", 2499, None, 1),
        (1, "2026-11-02T05:30:00+00:00", 2199, 2499, 1),
        (2, "2026-11-02T05:30:00+00:00", 2149, None, 1),
    ]
    conn.executemany("INSERT INTO observations (product_id, observed_at, price, previous_price, in_stock) "
                     "VALUES (?, ?, ?, ?, ?)", obs)
    conn.commit()


def test_find_by_url_and_id(conn):
    seed(conn)
    assert find_product(conn, "https://zoommer.ge/mobiluri-telefonebi/whatever-p54361")["id"] == 1
    assert find_product(conn, "https://www.alta.ge/x/y-p777")["id"] == 2
    assert find_product(conn, "777", "alta")["id"] == 2
    assert find_product(conn, "https://example.com/x-p1") is None


def test_search_across_stores_cheapest_first(conn):
    seed(conn)
    r = search(conn, "pixel GREEN")
    assert [x["store_id"] for x in r] == ["alta", "zoommer"]
    assert r[1]["price"] == 2199 and r[1]["previous_price"] == 2499


def test_history_collapses_unchanged_snapshots(conn):
    seed(conn)
    h = price_history(conn, 1)
    assert len(h) == 2
    assert h[0]["price"] == 2499 and h[0]["snapshots"] == 2
    assert h[1]["previous_price"] == 2499


def test_cli_history_by_url(conn, monkeypatch, capsys, tmp_path):
    from pricewatch import config
    db = tmp_path / "pw.db"
    monkeypatch.setattr(config, "DB_PATH", str(db))
    from pricewatch.db import connect
    c = connect(str(db)); seed(c); c.close()
    main(["history", "https://zoommer.ge/a/google-pixel-11-p54361"])
    out = capsys.readouterr().out
    assert "2026-11-01 → 2026-11-01" in out and "2,499₾" in out and "crossed-out 2,499₾" in out
    main(["search", "pixel"])
    assert "alta" in capsys.readouterr().out
