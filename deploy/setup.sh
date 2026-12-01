#!/usr/bin/env bash
# One-time server setup, run as root AFTER the bootstrap steps in README.md
# (which create the pricewatch user, its GitHub deploy key, and the clone).
#
#   bash /home/pricewatch/price-helper/deploy/setup.sh you@yourmail.com
#
# Installs dependencies, runs the tests, and starts the first full pass in the
# background. Cron is installed automatically when the first pass finishes.
set -euo pipefail

CONTACT="${1:-}"
if [[ -z "$CONTACT" ]]; then
  echo "Usage: setup.sh <your-email>   (shown to the stores in our User-Agent)"; exit 1
fi
HOME_DIR=/home/pricewatch
APP=$HOME_DIR/price-helper

if [[ ! -d $APP/.git ]]; then
  echo "No checkout at $APP. Do the bootstrap steps in README.md first."; exit 1
fi

echo "==> Packages and timezone"
apt-get update -qq
apt-get install -y -qq git python3-venv sqlite3 >/dev/null
timedatectl set-timezone Asia/Tbilisi || true

echo "==> Python environment and tests"
sudo -iu pricewatch bash <<EOF
set -euo pipefail
cd $APP
git pull -q --ff-only
python3 -m venv .venv
.venv/bin/pip install -q -r requirements.txt
.venv/bin/python -m pytest -q
grep -q PRICEWATCH_CONTACT ~/.profile || echo 'export PRICEWATCH_CONTACT="$CONTACT"' >> ~/.profile
mkdir -p logs
EOF

echo "==> First full pass (runs in the background for most of a day)"
sudo -iu pricewatch bash -c "cd $APP && nohup deploy/first_run.sh > logs/first-run.log 2>&1 &"

cat <<MSG

Done. The first pass is running. Check progress any time with:
  sudo -iu pricewatch bash -c 'cd $APP && .venv/bin/python -m pricewatch stats'
  sudo -iu pricewatch tail -f $APP/logs/first-run.log

The twice-daily schedule switches on by itself when the first pass finishes.
MSG
