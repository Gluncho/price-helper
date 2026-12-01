"""A polite HTTP client.

Rules we follow on purpose:
- identify ourselves honestly in the User-Agent;
- wait the store's delay between every request;
- retry only on server errors and timeouts, with backoff;
- treat 403 / 429 / a Cloudflare challenge as "blocked" and stop the run
  for that store. We never try to get around a block.
"""

import time
import requests

from .config import USER_AGENT


class Blocked(Exception):
    """The store is refusing us. Stop and let a human decide."""


class FetchResult:
    def __init__(self, status: int, text: str, url: str):
        self.status = status
        self.text = text
        self.url = url


CHALLENGE_MARKERS = (
    "Attention Required! | Cloudflare",
    "cf-challenge",
    "Just a moment...",
    "/cdn-cgi/challenge-platform/h/",
)


def looks_like_challenge(status: int, text: str) -> bool:
    if status in (403, 429, 503) and any(m in text for m in CHALLENGE_MARKERS):
        return True
    # A 200 that is actually an interstitial page
    head = text[:3000]
    return "Just a moment..." in head and "challenge" in head


class PoliteClient:
    def __init__(self, delay_seconds: float, session=None, sleep=time.sleep,
                 max_retries: int = 3, timeout: float = 30):
        self.delay = delay_seconds
        self.session = session or requests.Session()
        self.session.headers.update({
            "User-Agent": USER_AGENT,
            "Accept-Language": "ka,en;q=0.8",
        })
        self.sleep = sleep
        self.max_retries = max_retries
        self.timeout = timeout
        self._last = 0.0

    def _wait(self):
        elapsed = time.monotonic() - self._last
        if elapsed < self.delay:
            self.sleep(self.delay - elapsed)
        self._last = time.monotonic()

    def get(self, url: str) -> FetchResult:
        backoff = max(self.delay, 2.0)
        for attempt in range(self.max_retries + 1):
            self._wait()
            try:
                r = self.session.get(url, timeout=self.timeout)
            except requests.RequestException as e:
                if attempt == self.max_retries:
                    return FetchResult(0, str(e), url)
                self.sleep(backoff)
                backoff *= 2
                continue
            if looks_like_challenge(r.status_code, r.text) or r.status_code in (403, 429):
                raise Blocked(f"{r.status_code} from {url}")
            if r.status_code >= 500 and attempt < self.max_retries:
                self.sleep(backoff)
                backoff *= 2
                continue
            return FetchResult(r.status_code, r.text, url)
        return FetchResult(0, "unreachable", url)
