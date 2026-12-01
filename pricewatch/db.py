"""SQLite storage. WAL mode so the three store scrapers can run in parallel."""

import sqlite3
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS products (
    id               INTEGER PRIMARY KEY,
    store_id         TEXT NOT NULL,
    store_product_id TEXT NOT NULL,          -- the -p12345 number in the URL
    url              TEXT NOT NULL,
    name             TEXT,
    brand            TEXT,
    category         TEXT,
    parent_category  TEXT,
    barcode          TEXT,
    model_hint       TEXT,                   -- e.g. Elite puts the model code in description
    image_url        TEXT,
    first_seen       TEXT NOT NULL,
    last_in_sitemap  TEXT,
    last_scraped     TEXT,
    last_status      TEXT,                   -- ok | not_found | parse_error | http_error | blocked
    active           INTEGER NOT NULL DEFAULT 1,
    canonical_id     INTEGER,                -- same item across stores (filled by matching later)
    UNIQUE (store_id, store_product_id)
);

CREATE TABLE IF NOT EXISTS observations (
    id             INTEGER PRIMARY KEY,
    product_id     INTEGER NOT NULL REFERENCES products(id),
    observed_at    TEXT NOT NULL,
    price          REAL NOT NULL,
    previous_price REAL,                     -- the crossed-out "old" price the store shows
    in_stock       INTEGER                   -- 1, 0, or NULL when the store doesn't say
);
CREATE INDEX IF NOT EXISTS idx_obs_product_time ON observations(product_id, observed_at);

CREATE TABLE IF NOT EXISTS runs (
    id           INTEGER PRIMARY KEY,
    store_id     TEXT NOT NULL,
    kind         TEXT NOT NULL,              -- discover | refresh
    started_at   TEXT NOT NULL,
    finished_at  TEXT,
    attempted    INTEGER DEFAULT 0,
    ok           INTEGER DEFAULT 0,
    not_found    INTEGER DEFAULT 0,
    parse_errors INTEGER DEFAULT 0,
    http_errors  INTEGER DEFAULT 0,
    blocked      INTEGER DEFAULT 0,
    discovered   INTEGER DEFAULT 0,          -- discover runs: product URLs found in sitemaps
    new_products INTEGER DEFAULT 0,
    stopped_reason TEXT                      -- why the run ended early, if it did
);

CREATE TABLE IF NOT EXISTS run_errors (
    id          INTEGER PRIMARY KEY,
    run_id      INTEGER NOT NULL REFERENCES runs(id),
    product_id  INTEGER,
    url         TEXT,
    kind        TEXT,
    detail      TEXT,
    sample_path TEXT                         -- saved page snippet for the repair agent
);
"""


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def connect(path: str) -> sqlite3.Connection:
    if path != ":memory:":
        Path(path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path, timeout=30)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA busy_timeout=30000")
    conn.execute("PRAGMA foreign_keys=ON")
    conn.executescript(SCHEMA)
    return conn


def start_run(conn, store_id: str, kind: str) -> int:
    cur = conn.execute(
        "INSERT INTO runs (store_id, kind, started_at) VALUES (?, ?, ?)",
        (store_id, kind, now_iso()),
    )
    conn.commit()
    return cur.lastrowid


def finish_run(conn, run_id: int, counts: dict, stopped_reason: str | None = None):
    cols = ", ".join(f"{k} = ?" for k in counts)
    conn.execute(
        f"UPDATE runs SET {cols}, finished_at = ?, stopped_reason = ? WHERE id = ?",
        (*counts.values(), now_iso(), stopped_reason, run_id),
    )
    conn.commit()


def log_error(conn, run_id, product_id, url, kind, detail, sample_path=None):
    conn.execute(
        "INSERT INTO run_errors (run_id, product_id, url, kind, detail, sample_path) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (run_id, product_id, url, kind, (detail or "")[:500], sample_path),
    )
