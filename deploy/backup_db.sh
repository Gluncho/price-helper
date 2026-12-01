#!/usr/bin/env bash
# Daily consistent copy of the database; keeps 14 days. The price history is the
# whole value of this project, so also copy backups/ off the server regularly.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p backups
STAMP=$(date +%Y-%m-%d)
[[ -f "backups/pricewatch-$STAMP.db" ]] && exit 0
python - "$STAMP" <<'PY'
import sqlite3, sys
src = sqlite3.connect("data/pricewatch.db")
dst = sqlite3.connect(f"backups/pricewatch-{sys.argv[1]}.db")
src.backup(dst); dst.close(); src.close()
PY
gzip -f "backups/pricewatch-$STAMP.db"
find backups -name 'pricewatch-*.db.gz' -mtime +14 -delete
deploy/offsite_backup.sh || echo "off-site backup failed"
