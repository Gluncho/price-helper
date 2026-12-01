import pytest

from pricewatch.parse import (parse_product, parse_sitemap, product_id_from_url,
                              ParseError, NotFound)
from .conftest import (ZOOMMER_DISCOUNTED, ALTA_DEAD, ELITE_PLAIN, product_page,
                       next_page, sitemap_index)


def test_zoommer_discount_uses_previous_price_even_when_flag_false():
    p = parse_product(product_page(ZOOMMER_DISCOUNTED))
    assert p["price"] == 2199
    assert p["previous_price"] == 2499      # hasDiscount was False on the real page
    assert p["in_stock"] == 1
    assert p["store_product_id"] == "54361"


def test_alta_dead_listing():
    p = parse_product(product_page(ALTA_DEAD))
    assert p["price"] == 1 and p["in_stock"] == 0
    assert p["name"] == "Logitech M180 Black"


def test_elite_model_code_and_decimal_price():
    p = parse_product(product_page(ELITE_PLAIN))
    assert p["price"] == 249.99
    assert p["model_hint"] == "EF-DX211BBRGRU"
    assert p["in_stock"] == 1


def test_previous_price_not_higher_is_ignored():
    p = parse_product(product_page({**ELITE_PLAIN, "previousPrice": 249.99}))
    assert p["previous_price"] is None


def test_missing_next_data_is_parse_error():
    with pytest.raises(ParseError):
        parse_product("<html><body>redesigned site</body></html>")


def test_renamed_price_field_is_parse_error():
    broken = {k: v for k, v in ELITE_PLAIN.items() if k != "price"} | {"salePrice": 249.99}
    with pytest.raises(ParseError, match="no 'price'"):
        parse_product(product_page(broken))


def test_removed_product_is_not_found():
    with pytest.raises(NotFound):
        parse_product(next_page({}, page="/404"))
    with pytest.raises(NotFound):
        parse_product(next_page({"initialProductData": {"product": None}}))


def test_unexpected_page_shape_is_parse_error():
    with pytest.raises(ParseError, match="initialProductData"):
        parse_product(next_page({"somethingNew": {}}))


def test_sitemap_and_ids():
    xml = sitemap_index(["https://zoommer.ge/sitemap/products/it-c460.xml"])
    assert parse_sitemap(xml) == ["https://zoommer.ge/sitemap/products/it-c460.xml"]
    assert product_id_from_url("https://zoommer.ge/it/tp-link-archer-c6-ac1200-black-p38837") == "38837"
    assert product_id_from_url("https://alta.ge/mtversasruti-c12") is None
