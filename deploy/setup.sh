#!/usr/bin/env bash
# One-time server setup. Run on a fresh Ubuntu/Debian server as root:
#
#   curl -fsSL https://raw.githubusercontent.com/Gluncho/price-helper/main/deploy/setup.sh | bash -s -- you@yourmail.com
#
# It creates a `pricewatch` user, installs the code, runs the tests, and starts
# the first full pass in the background. Cron is installed automatically when
# the first pass finishes.
set -euo pipefail

CONTACT="${1:-}"
if [[ -z "$CONTACT" ]]; then
  echo "Usage: setup.sh <your-email>   (shown to the stores in our User-Agent)"; exit 1
fi
REPO="https://github.com/Gluncho/price-helper.git"
HOME_DIR=/home/pricewatch
APP=$HOME_DIR/price-helper

echo "==> Packages and timezone"
apt-get update -qq
apt-get install -y -qq git python3-venv sqlite3 >/dev/null
timedatectl set-timezone Asia/Tbilisi || true

echo "==> User"
id pricewatch >/dev/null 2>&1 || adduser --disabled-password --gecos "" pricewatch

echo "==> Code"
sudo -iu pricewatch bash <<EOF
set -euo pipefail
[[ -d $APP ]] || git clone -q $REPO $APP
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

Cron starts automatically when the first pass finishes.

Last step, for the daily health reports: the server needs permission to push
to the repo's health-reports branch. Run:
  sudo -iu pricewatch ssh-keygen -t ed25519 -N "" -f $HOME_DIR/.ssh/id_ed25519
  sudo -iu pricewatch cat $HOME_DIR/.ssh/id_ed25519.pub
and add that key on GitHub: repo Settings > Deploy keys > Add, tick "Allow write access".
Then:
  sudo -iu pricewatch git -C $APP remote set-url origin git@github.com:Gluncho/price-helper.git
MSG
