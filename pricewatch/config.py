"""Store configuration.

All three stores run on the same e-commerce platform: Next.js pages that embed
the product as JSON in <script id="__NEXT_DATA__">, at
props.pageProps.initialProductData.product, with the same field names
(price, previousPrice, barCode, ...). One parser covers all of them.

Delays are deliberately conservative. Elite's robots.txt asks for
Crawl-delay: 5, so we use 5 seconds there.
"""

from dataclasses import dataclass, field
import os


@dataclass(frozen=True)
class StoreConfig:
    id: str
    name: str
    base_url: str
    sitemap_index: str
    # Only sitemap entries whose URL contains this substring are product sitemaps.
    product_sitemap_marker: str
    # Seconds to wait between requests to this store.
    delay_seconds: float
    # Max wall-clock seconds one refresh run may spend on this store.
    run_budget_seconds: int
    # Language prefixes to skip in sitemaps (we only track the Georgian URL).
    skip_prefixes: tuple = field(default=("/en/", "/ru/"))


STORES = {
    "zoommer": StoreConfig(
        id="zoommer",
        name="Zoommer",
        base_url="https://zoommer.ge",
        sitemap_index="https://zoommer.ge/sitemap_index.xml",
        product_sitemap_marker="/sitemap/products/",
        delay_seconds=1.5,
        run_budget_seconds=80 * 60,
    ),
    "alta": StoreConfig(
        id="alta",
        name="Alta",
        base_url="https://alta.ge",
        sitemap_index="https://alta.ge/sitemap.xml",
        product_sitemap_marker="sitemap-products",
        delay_seconds=2.0,
        run_budget_seconds=120 * 60,
    ),
    "elite": StoreConfig(
        id="elite",
        name="Elite Electronics",
        base_url="https://ee.ge",
        sitemap_index="https://ee.ge/sitemap.xml",
        product_sitemap_marker="/sitemap/products/",
        delay_seconds=5.0,  # robots.txt: Crawl-delay: 5
        run_budget_seconds=120 * 60,
    ),
}

DB_PATH = os.environ.get("PRICEWATCH_DB", "data/pricewatch.db")
REPORTS_DIR = os.environ.get("PRICEWATCH_REPORTS", "reports")

# Sent with every request so store owners can see who we are and reach us.
CONTACT = os.environ.get("PRICEWATCH_CONTACT", "contact@example.com")
USER_AGENT = f"PriceWatchGE/0.1 (price history research; contact: {CONTACT})"

# A product counts as "active" (checked every run) if it has a real price and
# was not reported out of stock / gone. Inactive products are rechecked
# weekly in a small slice of each run.
PLACEHOLDER_PRICE_MAX = 1.0      # Alta lists dead products at price 1
INACTIVE_RECHECK_DAYS = 7
INACTIVE_BUDGET_SHARE = 0.10     # share of each run spent on inactive products
