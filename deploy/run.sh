#!/usr/bin/env bash
# Twice-daily job: update code, refresh all stores in parallel, check health,
# publish reports. Usage: deploy/run.sh [discover]
set -uo pipefail
cd "$(dirname "$0")/.."
[[ -f ~/.profile ]] && source ~/.profile
source .venv/bin/activate
export PYTHONUNBUFFERED=1
mkdir -p logs
LOG="logs/$(date +%Y-%m-%d_%H%M).log"

git pull --ff-only --quiet || echo "git pull failed; running current code" >>"$LOG"

if [[ "${1:-}" == "discover" ]]; then
  python -m pricewatch discover >>"$LOG" 2>&1
fi

for store in zoommer alta elite; do
  python -m pricewatch refresh "$store" >>"$LOG" 2>&1 &
done
wait

python -m pricewatch health >>"$LOG" 2>&1
deploy/publish_reports.sh >>"$LOG" 2>&1
deploy/backup_db.sh >>"$LOG" 2>&1
git rev-parse HEAD > .last_run_commit
