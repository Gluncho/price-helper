# PriceWatch Georgia

Price history for Georgian electronics stores (Zoommer, Alta, Elite), to tell
real discounts from fake ones. See `CLAUDE.md` for how it works and the rules.

## Server setup (once, about 20 minutes)

You need a small Linux server (1 vCPU / 1 GB RAM is plenty; any provider, about
$5/month) and a private GitHub repo containing this code.

```bash
# 1. User, timezone, tools
sudo adduser --disabled-password pricewatch
sudo timedatectl set-timezone Asia/Tbilisi
sudo apt-get install -y git python3-venv sqlite3

# 2. Code
sudo -iu pricewatch
git clone git@github.com:<you>/pricewatch.git && cd pricewatch
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q                      # should print: 22 passed

# 3. Identify yourself to the stores (shown in our User-Agent)
echo 'export PRICEWATCH_CONTACT="you@yourmail.com"' >> ~/.bashrc && source ~/.bashrc
```

The server needs push access to the repo (only for the `health-reports` branch):
add a deploy key with write access in GitHub, under Settings > Deploy keys.

## First run (takes most of a day; start it in the morning)

```bash
python -m pricewatch discover            # a few minutes: reads all sitemaps
# Visit every known product once to learn which are live. Alta and Elite take
# 8-10 hours each at our polite speed, so run them in the background:
for s in zoommer alta elite; do
  nohup python -m pricewatch refresh $s --full --budget 43200 > logs/first-$s.log 2>&1 &
done
python -m pricewatch stats               # check progress any time
```

When those finish:

```bash
python -m pricewatch health              # should say: health: ok
crontab deploy/crontab.example           # edit PW= path first
```

From then on it runs at 05:30 and 17:30 every day, reads sitemaps on Sundays,
publishes health reports to the `health-reports` branch, and backs up the
database daily into `backups/`. Copy `backups/` off the server now and then:
the price history is the whole value of this project.

## Useful commands

```bash
python -m pricewatch stats
python -m pricewatch verdict zoommer 54361     # is this product's discount real?
cat reports/health/$(date +%F).md
```
