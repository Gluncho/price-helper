"""Command line.

  python -m pricewatch discover [store ...]      read sitemaps
  python -m pricewatch refresh  [store ...]      record prices (time-budgeted)
  python -m pricewatch refresh --full [store]    visit every known product
  python -m pricewatch health                    write reports/health/*; exit 0/1/2
  python -m pricewatch verdict <store> <id>      check one product's discount
  python -m pricewatch stats                     quick counts
"""

import argparse
import json
import sys

from . import config
from .db import connect
from .health import run_health
from .scrape import discover, refresh
from .verdict import judge_product


def main(argv=None):
    ap = argparse.ArgumentParser(prog="pricewatch")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("discover", "refresh"):
        p = sub.add_parser(name)
        p.add_argument("stores", nargs="*", default=list(config.STORES))
        if name == "refresh":
            p.add_argument("--full", action="store_true")
            p.add_argument("--budget", type=int, help="seconds per store")
    sub.add_parser("health")
    v = sub.add_parser("verdict")
    v.add_argument("store")
    v.add_argument("store_product_id")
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
                out = refresh(conn, store, full=args.full, budget_seconds=args.budget)
            print(sid, json.dumps(out, ensure_ascii=False))
        return 0

    if args.cmd == "health":
        report = run_health(conn)
        print(f"health: {report['level']}")
        return {"ok": 0, "warn": 1, "critical": 2}[report["level"]]

    if args.cmd == "verdict":
        row = conn.execute("SELECT id, name, url FROM products WHERE store_id=? AND store_product_id=?",
                           (args.store, args.store_product_id)).fetchone()
        if not row:
            sys.exit("product not found")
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
