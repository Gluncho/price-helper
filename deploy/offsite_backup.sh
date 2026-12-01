#!/usr/bin/env bash
# Weekly off-server copy of the newest database backup to the `db-backup`
# branch of the (private) GitHub repo. The branch keeps a single commit with
# the latest copy only, so the repo doesn't grow. Called from backup_db.sh.
#
# Restore on a new server:
#   git fetch origin db-backup && git show origin/db-backup:pricewatch-latest.db.gz > latest.db.gz
#   gunzip latest.db.gz && mkdir -p data && mv latest.db data/pricewatch.db
set -euo pipefail
cd "$(dirname "$0")/.."

MARKER=backups/.last_offsite
if [[ -f $MARKER ]] && [[ -z "$(find "$MARKER" -mtime +6)" ]] && [[ "${1:-}" != "--now" ]]; then
  exit 0   # pushed within the last week
fi

LATEST=$(ls -1t backups/pricewatch-*.db.gz 2>/dev/null | head -n1)
[[ -n "$LATEST" ]] || { echo "no backup to send"; exit 0; }
SIZE=$(stat -c %s "$LATEST")
if (( SIZE > 90 * 1024 * 1024 )); then
  echo "backup is $((SIZE / 1024 / 1024)) MB, too big for GitHub; move off-site backups to object storage"
  exit 1
fi

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
git -C "$TMP" init -q -b db-backup
cp "$LATEST" "$TMP/pricewatch-latest.db.gz"
printf 'Latest database backup: %s (%s bytes)\nSee deploy/offsite_backup.sh on main for how to restore.\n' \
  "$(basename "$LATEST")" "$SIZE" > "$TMP/README.txt"
git -C "$TMP" add -A
git -C "$TMP" -c user.email=server@pricewatch -c user.name=pricewatch-server \
  commit -qm "db backup $(basename "$LATEST")"
git -C "$TMP" push -q --force "$(git remote get-url origin)" db-backup
touch "$MARKER"
echo "off-site backup pushed: $(basename "$LATEST")"
