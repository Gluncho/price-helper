"""Parsing for the shared store platform (Zoommer, Alta, Elite).

Product pages embed the product at
    __NEXT_DATA__ -> props.pageProps.initialProductData.product
Observed fields (Dec 2026):
    id, name, barCode, price, previousPrice, description,
    isInStock (Zoommer), storageQuantity (Alta, Elite),
    brandName, categoryName, parentCategoryName, imageUrl.

If a store changes its page, parse_product raises ParseError with a short
explanation. The scraper saves a sample of the page so the repair agent can
fix this file against real data.
"""

import json
import re
import xml.etree.ElementTree as ET

NEXT_DATA_RE = re.compile(
    r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', re.DOTALL
)
PRODUCT_ID_RE = re.compile(r"-p(\d+)(?:[/?#]|$)")


class ParseError(Exception):
    pass


class NotFound(Exception):
    """The page exists but holds no product (removed listing)."""


def extract_next_data(html: str) -> dict:
    m = NEXT_DATA_RE.search(html)
    if not m:
        raise ParseError("no __NEXT_DATA__ script on page")
    try:
        return json.loads(m.group(1))
    except json.JSONDecodeError as e:
        raise ParseError(f"__NEXT_DATA__ is not valid JSON: {e}") from e


def _num(v):
    if v is None or v == "":
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        raise ParseError(f"price field is not a number: {v!r}")


def parse_product(html: str) -> dict:
    data = extract_next_data(html)
    page_props = (data.get("props") or {}).get("pageProps") or {}
    if "initialProductData" not in page_props:
        # Removed products render a page without product data.
        if data.get("page") in ("/404", "/_error") or not page_props:
            raise NotFound("page has no product data")
        raise ParseError(
            "pageProps has no initialProductData; keys: "
            + ", ".join(sorted(page_props.keys()))[:300]
        )
    product = (page_props.get("initialProductData") or {}).get("product")
    if not product:
        raise NotFound("initialProductData.product is empty")
    if "price" not in product:
        raise ParseError("product has no 'price' field; keys: "
                         + ", ".join(sorted(product.keys()))[:300])

    price = _num(product.get("price"))
    if price is None:
        raise ParseError("price is empty")
    previous = _num(product.get("previousPrice"))
    if previous is not None and previous <= price:
        previous = None  # a crossed-out price that isn't higher is not a discount claim

    if "isInStock" in product and product["isInStock"] is not None:
        in_stock = 1 if product["isInStock"] else 0
    elif "storageQuantity" in product and product["storageQuantity"] is not None:
        # Unverified meaning for Alta/Elite: see CLAUDE.md "open questions".
        in_stock = 1 if product["storageQuantity"] > 0 else 0
    else:
        in_stock = None

    name = (product.get("name") or "").strip()
    return {
        "store_product_id": str(product.get("id")),
        "name": name,
        "brand": product.get("brandName"),
        "category": product.get("categoryName"),
        "parent_category": product.get("parentCategoryName"),
        "barcode": product.get("barCode"),
        "model_hint": (product.get("description") or None) if isinstance(
            product.get("description"), str) and len(product.get("description") or "") < 60 else None,
        "image_url": product.get("imageUrl"),
        "price": price,
        "previous_price": previous,
        "in_stock": in_stock,
    }


def parse_sitemap(xml_text: str) -> list[str]:
    """Return all <loc> values from a sitemap or sitemap index."""
    try:
        root = ET.fromstring(xml_text.encode("utf-8"))
    except ET.ParseError as e:
        raise ParseError(f"sitemap is not valid XML: {e}") from e
    return [el.text.strip() for el in root.iter() if el.tag.endswith("loc") and el.text]


def product_id_from_url(url: str) -> str | None:
    m = PRODUCT_ID_RE.search(url)
    return m.group(1) if m else None
