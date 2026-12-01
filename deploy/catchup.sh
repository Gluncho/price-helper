#!/usr/bin/env bash
# Hourly: if a fix was merged since the last run, pull it and re-run the stores
# that failed (but not blocked ones). This keeps a broken day to a few hours of
# missing data instead of a full day.
set -uo pipefail
cd "$(dirname "$0")/.."
[[ -f ~/.profile ]] && source ~/.profile
source .venv/bin/activate

git fetch --quiet origin main || exit 0
[[ "$(git rev-parse origin/main)" == "$(cat .last_run_commit 2>/dev/null)" ]] && exit 0

git pull --ff-only --quiet || exit 0
FAILED=$(python - <<'PY'
import json
r = json.load(open("reports/health/latest.json"))
print(" ".join(s["store"] for s in r["stores"]
               if s["level"] == "critical"
               and not any(i["code"] == "blocked" for i in s["issues"])))
PY
)
if [[ -n "$FAILED" ]]; then
  LOG="logs/$(date +%Y-%m-%d_%H%M)-catchup.log"
  for store in $FAILED; do
    python -m pricewatch refresh "$store" >>"$LOG" 2>&1 &
  done
  wait
  python -m pricewatch health >>"$LOG" 2>&1
  deploy/publish_reports.sh >>"$LOG" 2>&1
fi
git rev-parse HEAD > .last_run_commit
