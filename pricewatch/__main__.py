"""Command line.

  python -m pricewatch discover [store ...]      read sitemaps
  python -m pricewatch refresh  [store ...]      record prices (time-budgeted)
  python -m pricewatch refresh --full [store]    visit every known product
  python -m pricewatch health                    write reports/health/*; exit 0/1/2
  python -m pricewatch search "pixel 11"         find products by name, all stores
  python -m pricewatch history <url>             price history of one product
  python -m pricewatch history <store> <id>      same, by store and product id
  python -m pricewatch verdict <url>             is its current discount real?
  python -m pricewatch stats                     quick counts
"""

import argparse
import json
import sys

from . import config
from .db import connect
from .health import run_health
from .lookup import find_product, search, price_history
from .scrape import discover, refresh
from .verdict import judge_product


def _price(v):
    return "-" if v is None else f"{v:,.2f}".rstrip("0").rstrip(".") + "₾"


def _resolve(conn, args):
    store, ref = (None, args.ref[0]) if len(args.ref) == 1 else (args.ref[0], args.ref[1])
    row = find_product(conn, ref, store)
    if not row:
        sys.exit("Product not found. Use a zoommer.ge / alta.ge / ee.ge product link, "
                 "or: <store> <id>. Try `search` first.")
    return row


def main(argv=None):
    ap = argparse.ArgumentParser(prog="pricewatch")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("discover", "refresh"):
        p = sub.add_parser(name)
        p.add_argument("stores", nargs="*", default=list(config.STORES))
        if name == "refresh":
            p.add_argument("--full", action="store_true")
            p.add_argument("--budget", type=int, help="seconds per store")
            p.add_argument("--limit", type=int, help="visit at most N products (test runs)")
    sub.add_parser("health")
    s = sub.add_parser("search")
    s.add_argument("text")
    for name in ("history", "verdict"):
        p = sub.add_parser(name)
        p.add_argument("ref", nargs="+", help="product URL, or <store> <id>")
    sub.add_parser("stats")
    args = ap.parse_args(argv)

    conn = connect(config.DB_PATH)

    if args.cmd in ("discover", "refresh"):
        for sid in args.stores:
            if sid not in config.STORES:
                sys.exit(f"unknown store {sid}; choose from {', '.join(config.STORES)}")
            store = config.STORES[sid]
            if args.cmd == "discover":
                out = discover(conn, store)
            else:
                out = refresh(conn, store, full=args.full, budget_seconds=args.budget,
                              limit=args.limit)
            print(sid, json.dumps(out, ensure_ascii=False))
        return 0

    if args.cmd == "health":
        report = run_health(conn)
        print(f"health: {report['level']}")
        return {"ok": 0, "warn": 1, "critical": 2}[report["level"]]

    if args.cmd == "search":
        results = search(conn, args.text)
        if not results:
            print("No products match.")
        for r in results:
            sale = f"  (was {_price(r['previous_price'])})" if r["previous_price"] else ""
            gone = "" if r["active"] else "  [not on sale]"
            print(f"{r['store_id']:8} {r['store_product_id']:>7}  {_price(r['price']):>10}{sale}  "
                  f"{r['name']}{gone}")
        return 0

    if args.cmd == "history":
        row = _resolve(conn, args)
        print(f"{row['name']}  ({row['store_id']})\n{row['url']}\n")
        changes = price_history(conn, row["id"])
        if not changes:
            print("No prices recorded yet.")
        for c in changes:
            sale = f"  crossed-out {_price(c['previous_price'])}" if c["previous_price"] else ""
            stock = {0: "  out of stock", 1: "", None: ""}[c["in_stock"]]
            print(f"{c['from'][:10]} → {c['until'][:10]}  {_price(c['price']):>10}{sale}{stock}")
        return 0

    if args.cmd == "verdict":
        row = _resolve(conn, args)
        print(json.dumps({"name": row["name"], "url": row["url"], **judge_product(conn, row["id"])},
                         ensure_ascii=False, indent=2))
        return 0

    if args.cmd == "stats":
        for r in conn.execute(
                "SELECT store_id, COUNT(*) n, SUM(active) active, "
                "SUM(last_scraped IS NOT NULL) scraped FROM products GROUP BY store_id"):
            print(dict(r))
        print("observations:", conn.execute("SELECT COUNT(*) FROM observations").fetchone()[0])
        return 0


if __name__ == "__main__":
    sys.exit(main())
