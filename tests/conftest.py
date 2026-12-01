"""Test helpers. Product payloads mirror real fields seen on the stores (Dec 2026)."""

import json
import pytest

from pricewatch import config
from pricewatch.db import connect


def next_page(page_props: dict, page: str = "/[dynamic-page]/[name]") -> str:
    data = {"props": {"pageProps": page_props}, "page": page, "buildId": "test"}
    return ('<!DOCTYPE html><html><head></head><body><div id="__next"></div>'
            f'<script id="__NEXT_DATA__" type="application/json">{json.dumps(data, ensure_ascii=False)}</script>'
            "</body></html>")


# Zoommer: real values from the Google Pixel 11 listing (crossed-out price present)
ZOOMMER_DISCOUNTED = {
    "id": 54361, "name": "Google Pixel 11 5G 12/256GB Pistachio Green",
    "barCode": "ZOOM-040470", "price": 2199, "previousPrice": 2499,
    "hasDiscount": False, "discountPercent": 0, "isInStock": True,
    "brandName": None, "categoryName": "Google",
    "parentCategoryName": "მობილური ტელეფონები",
    "imageUrl": "https://s3.zoommer.ge/site/c60dc037_Thumb.jpeg", "description": None,
}
# Alta: real dead listing from the sitemap (price 1, no stock)
ALTA_DEAD = {
    "id": 36, "name": "Logitech M180 Black   ", "barCode": "53529", "price": 1,
    "previousPrice": None, "storageQuantity": 0, "description": None,
    "categoryName": "კომპიუტერის აქსესუარები",
    "parentCategoryName": "კომპიუტერული ტექნიკა და აქსესუარები",
}
# Elite: real listing; model code lives in description
ELITE_PLAIN = {
    "id": 5504, "name": "Samsung Galaxy Tab A9 Plus Book Cover EF-DX211BBRGRU",
    "barCode": "I95029", "description": "EF-DX211BBRGRU", "price": 249.99,
    "previousPrice": None, "storageQuantity": 3,
    "categoryName": "პლანშეტის ქეისი", "parentCategoryName": "კომპიუტერები და გეიმინგი",
}

CLOUDFLARE_BLOCK = ("<!DOCTYPE html><html><head><title>Attention Required! | Cloudflare</title>"
                    "</head><body>blocked</body></html>")


def product_page(product: dict) -> str:
    return next_page({"initialProductData": {"product": product}, "initialSharePageData": {}})


def sitemap_index(urls):
    locs = "".join(f"<sitemap><loc>{u}</loc></sitemap>" for u in urls)
    return f'<?xml version="1.0"?><sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{locs}</sitemapindex>'


def urlset(urls):
    locs = "".join(f"<url><loc>{u}</loc></url>" for u in urls)
    return f'<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{locs}</urlset>'


class FakeResponse:
    def __init__(self, status, text):
        self.status_code = status
        self.text = text


class FakeSession:
    """Maps URL -> (status, body) or a callable returning that."""

    def __init__(self, routes):
        self.routes = routes
        self.headers = {}
        self.calls = []

    def get(self, url, timeout=None):
        self.calls.append(url)
        r = self.routes.get(url, (404, "not found"))
        if callable(r):
            r = r()
        return FakeResponse(*r)


@pytest.fixture
def conn(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "REPORTS_DIR", str(tmp_path / "reports"))
    c = connect(":memory:")
    yield c
    c.close()


@pytest.fixture
def client_for():
    from pricewatch.fetch import PoliteClient

    def make(routes):
        session = FakeSession(routes)
        return PoliteClient(0, session=session, sleep=lambda s: None), session
    return make
