#!/usr/bin/env bash
# First full pass: read sitemaps, visit every product once (all three stores in
# parallel, up to 12 hours each), check health, then install the cron schedule.
set -uo pipefail
cd "$(dirname "$0")/.."
source ~/.profile
source .venv/bin/activate
mkdir -p logs

echo "$(date) discover"
python -m pricewatch discover

for s in zoommer alta elite; do
  echo "$(date) full refresh: $s"
  python -m pricewatch refresh "$s" --full --budget 43200 > "logs/first-$s.log" 2>&1 &
done
wait
echo "$(date) first pass finished"
python -m pricewatch stats
python -m pricewatch health
deploy/publish_reports.sh || echo "Reports not published yet (deploy key missing?)"

# Install the schedule with this checkout's real path.
sed "s|^PW=.*|PW=$(pwd)|" deploy/crontab.example | crontab -
echo "$(date) cron installed:"
crontab -l
