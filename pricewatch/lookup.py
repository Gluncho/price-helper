"""Look up products and their price history. The same functions will back the
website, browser extension and Telegram bot later."""

from .parse import product_id_from_url


def find_product(conn, ref: str, store_id: str | None = None):
    """ref is a product URL, or a store product id together with store_id."""
    if ref.startswith("http"):
        pid = product_id_from_url(ref)
        host = ref.split("/")[2].removeprefix("www.")
        store_id = {"zoommer.ge": "zoommer", "alta.ge": "alta", "ee.ge": "elite"}.get(host)
        if not pid or not store_id:
            return None
        ref = pid
    if not store_id:
        return None
    return conn.execute(
        "SELECT * FROM products WHERE store_id=? AND store_product_id=?", (store_id, ref)
    ).fetchone()


def search(conn, text: str, limit: int = 20) -> list[dict]:
    """Case-insensitive search over product names, every word must match."""
    words = [w for w in text.lower().split() if w]
    if not words:
        return []
    where = " AND ".join("LOWER(p.name) LIKE ?" for _ in words)
    rows = conn.execute(
        f"""
        SELECT p.store_id, p.store_product_id, p.name, p.url, p.active,
               o.price, o.previous_price, o.observed_at
        FROM products p
        LEFT JOIN observations o ON o.id = (
            SELECT id FROM observations WHERE product_id = p.id
            ORDER BY observed_at DESC LIMIT 1)
        WHERE {where}
        ORDER BY p.active DESC, o.price IS NULL, o.price
        LIMIT ?
        """, (*[f"%{w}%" for w in words], limit)).fetchall()
    return [dict(r) for r in rows]


def price_history(conn, product_id: int) -> list[dict]:
    """One entry per price change, oldest first, with how long it lasted."""
    rows = conn.execute(
        "SELECT observed_at, price, previous_price, in_stock FROM observations "
        "WHERE product_id=? ORDER BY observed_at", (product_id,)).fetchall()
    changes = []
    for r in rows:
        key = (r["price"], r["previous_price"], r["in_stock"])
        if changes and changes[-1]["_key"] == key:
            changes[-1]["until"] = r["observed_at"]
            changes[-1]["snapshots"] += 1
            continue
        changes.append({"_key": key, "from": r["observed_at"], "until": r["observed_at"],
                        "price": r["price"], "previous_price": r["previous_price"],
                        "in_stock": r["in_stock"], "snapshots": 1})
    for c in changes:
        del c["_key"]
    return changes
