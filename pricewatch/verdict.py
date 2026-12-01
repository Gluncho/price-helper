"""Is this discount real?

The test follows the EU price-indication rule (also what the Latvian regulator
checked): a sale price should be compared with the LOWEST price the store
charged in the previous 30 days, not with the crossed-out "old" price.

Verdicts:
  real        - at least 2% below the 30-day low
  marginal    - below the 30-day low by less than 2%
  fake        - not below the 30-day low at all
  insufficient_history - fewer than MIN_COVERAGE_DAYS of data before today
  no_claim    - the store isn't claiming a discount right now

We also flag "reference_never_seen": the crossed-out price is higher than
any price we observed in the last 90 days.

Wording rule for anything published: state facts ("the price on Nov 1 was
X"), never accusations ("store X cheats").
"""

from datetime import datetime, timedelta, timezone

WINDOW_DAYS = 30
MIN_COVERAGE_DAYS = 21
REAL_THRESHOLD = 0.02


def _parse(ts: str) -> datetime:
    return datetime.fromisoformat(ts)


def judge(observations: list[dict], now: datetime | None = None) -> dict:
    """observations: dicts with observed_at (ISO), price, previous_price; any order."""
    if not observations:
        return {"verdict": "no_data"}
    obs = sorted(observations, key=lambda o: o["observed_at"])
    current = obs[-1]
    now = now or _parse(current["observed_at"])
    if not current.get("previous_price"):
        return {"verdict": "no_claim", "price": current["price"]}

    today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    window_start = today_start - timedelta(days=WINDOW_DAYS)
    window = [o for o in obs if window_start <= _parse(o["observed_at"]) < today_start]
    result = {
        "price": current["price"],
        "claimed_old_price": current["previous_price"],
        "claimed_discount_pct": round(1 - current["price"] / current["previous_price"], 4),
    }
    if not window:
        return {**result, "verdict": "insufficient_history", "coverage_days": 0}
    coverage = (today_start.date() - _parse(window[0]["observed_at"]).date()).days
    if coverage < MIN_COVERAGE_DAYS:
        return {**result, "verdict": "insufficient_history", "coverage_days": coverage}

    low = min(o["price"] for o in window)
    low_at = min((o for o in window if o["price"] == low), key=lambda o: o["observed_at"])
    real_pct = (low - current["price"]) / low
    if real_pct >= REAL_THRESHOLD:
        verdict = "real"
    elif real_pct > 0:
        verdict = "marginal"
    else:
        verdict = "fake"

    since_90 = today_start - timedelta(days=90)
    older = [o["price"] for o in obs if since_90 <= _parse(o["observed_at"]) < today_start]
    reference_never_seen = bool(older) and current["previous_price"] > max(older)

    return {**result, "verdict": verdict, "low_30d": low,
            "low_30d_date": low_at["observed_at"][:10],
            "real_discount_pct": round(real_pct, 4), "coverage_days": coverage,
            "reference_never_seen": reference_never_seen}


def judge_product(conn, product_id: int) -> dict:
    rows = conn.execute(
        "SELECT observed_at, price, previous_price FROM observations "
        "WHERE product_id=? AND observed_at >= datetime('now', '-120 days')",
        (product_id,)).fetchall()
    return judge([dict(r) for r in rows], now=datetime.now(timezone.utc))
