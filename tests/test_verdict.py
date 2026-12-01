from datetime import datetime, timedelta, timezone

from pricewatch.verdict import judge

NOW = datetime(2026, 11, 27, 9, 0, tzinfo=timezone.utc)   # Black Friday morning


def series(prices_by_days_ago: dict, today_price, today_prev):
    obs = [{"observed_at": (NOW - timedelta(days=d)).isoformat(), "price": p, "previous_price": None}
           for d, p in prices_by_days_ago.items()]
    obs.append({"observed_at": NOW.isoformat(), "price": today_price, "previous_price": today_prev})
    return obs


def flat(price, days=35):
    return {d: price for d in range(1, days)}


def test_fake_discount_price_raised_before_sale():
    # Normal price 999 for a month, raised to 1199 a week before, "sale" back to 999 from 1199
    hist = flat(999) | {d: 1199 for d in range(1, 8)}
    r = judge(series(hist, 999, 1199), now=NOW)
    assert r["verdict"] == "fake"
    assert r["low_30d"] == 999
    assert r["claimed_discount_pct"] == round(1 - 999 / 1199, 4)


def test_real_discount():
    r = judge(series(flat(1199), 999, 1199), now=NOW)
    assert r["verdict"] == "real" and r["real_discount_pct"] > 0.15
    assert r["reference_never_seen"] is False


def test_marginal_discount():
    r = judge(series(flat(1000), 990, 1300), now=NOW)
    assert r["verdict"] == "marginal"
    assert r["reference_never_seen"] is True          # 1300 was never actually charged


def test_not_enough_history():
    r = judge(series({d: 999 for d in range(1, 10)}, 899, 999), now=NOW)
    assert r["verdict"] == "insufficient_history" and r["coverage_days"] == 9


def test_no_claim():
    assert judge(series(flat(999), 999, None), now=NOW)["verdict"] == "no_claim"
