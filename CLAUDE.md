# PriceWatch Georgia: notes for every session and agent

Read this first. It is the shared memory between the person who owns this
project, the building sessions, and the scheduled agents.

## What this is

A price-history tracker for Georgian electronics stores. Goal for now: collect
1–2 months of clean price data, then publish a report ("X% of discounts were
not real") and launch a site, browser extension and Telegram bot on top.

## How it works

- `python -m pricewatch discover` reads each store's sitemap and registers product URLs. Weekly.
- `python -m pricewatch refresh` visits product pages and records price, crossed-out price
  and stock into SQLite (`data/pricewatch.db`). Twice a day, time-budgeted per store.
- `python -m pricewatch health` checks the last runs and writes `reports/health/latest.json`
  plus a dated markdown summary. Exit code 0 ok, 1 warn, 2 critical.
- `deploy/run.sh` runs all of that on the server and publishes the reports to the
  `health-reports` git branch, where the daily agent reads them.

## The stores (checked 1 Dec 2026)

All three run on the same platform: Next.js product pages with the product JSON at
`__NEXT_DATA__ -> props.pageProps.initialProductData.product`. One parser
(`pricewatch/parse.py`) covers all three.

| Store | Products in sitemap | Delay | Notes |
|---|---|---|---|
| Zoommer (zoommer.ge) | ~2,650 | 1.5 s | Sitemap index at /sitemap_index.xml. Uses `isInStock`. Its `hasDiscount` flag can be false while `previousPrice` is set; we rely on `previousPrice`. |
| Alta (alta.ge) | ~16,900 | 2 s | Many dead listings at price 1 (treated as inactive). Category pages and `/api/proxy/v1/Products/v3` are behind Cloudflare (403): we do NOT use them. Uses `storageQuantity` (positive for buyable items). |
| Elite (ee.ge) | ~5,900 | 5 s | robots.txt says Crawl-delay: 5. API at ee-api.ee.ge needs auth: not used. Has both `isInStock` and `storageQuantity`; they can disagree (in physical stores but not online). We trust `isInStock`. `description` often holds the model code (useful for cross-store matching). |

## Rules (do not break these)

1. Never get around a block. If a store returns 403/429 or a Cloudflare challenge, the
   scraper stops for that store and health goes critical. A human decides what to do.
2. Never lower the delays or change the User-Agent to look like a browser.
3. Never push to `main` from an agent. Fixes go on a branch with a pull request.
4. Never edit or delete data in the database from an agent.
5. Anything published states facts ("the price on 1 Nov was 999₾"), never accusations.

## Open questions

- Alta/Elite "active" rule: we skip products with price ≤ 1 or in_stock = 0 except for
  a weekly recheck. After the first full run, check how many Alta products are
  inactive and whether some "only in store" items are wrongly excluded.
- Cross-store matching (canonical_id) is not built yet. Plan: model codes from names
  and Elite's description; Claude only for leftovers.

## Product direction (from the owner)

People use it to check one product's price history and compare its price across
stores. So cross-store matching is the next big piece after data collection.

## Status log

- 2026-12-01: Project created. Parser, scraper, health checks, verdict logic and tests
  written and passing against sample pages built from real store data. Not yet deployed.
- 2026-12-01: Added `search` / `history` commands, one-command server setup
  (`deploy/setup.sh`, `deploy/first_run.sh`). Pushed to GitHub. Waiting for a server.
- 2026-12-01: Verified on 10 real products (4 Zoommer, 3 Alta, 3 Elite) fetched through the
  owner's browser; saved as tests/fixtures/real_2026-12-01.json. Added `refresh --limit N`.
- 2026-12-01: Repo stays private. Server setup uses a GitHub deploy key (read + write) for
  cloning and for pushing health reports; see README.
- 2026-12-01: Deployed on a Hetzner cloud server (cpx02); first full pass started 20:52.
  Weekly off-site DB copy to the `db-backup` branch (deploy/offsite_backup.sh, called
  from backup_db.sh; single commit, force-pushed). Restore steps are in that script.
- 2026-12-01 22:45: BLOCKED. From the Hetzner server, all three stores answer 403 (Cloudflare)
  even for sitemaps; pages load fine from the owner's home browser. Per rule 1 we stopped.
  Do not route around this (no residential proxies, no browser User-Agent, no running the
  scraper from a home connection to dodge the check). Waiting on the owner's decision;
  the clean path is asking the stores to allow our server. Also fixed: report publishing
  (server had no git identity) and blocked sitemaps now report as `blocked`.
