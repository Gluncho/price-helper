# price-helper (PriceWatch Georgia)

Price history for Georgian electronics stores (Zoommer, Alta, Elite), to tell
real discounts from fake ones and compare prices across stores. See `CLAUDE.md`
for how it works and the rules.

## How it runs

Everything runs on a small rented Linux server (about $5/month from any
provider, e.g. Hetzner or DigitalOcean; the cheapest Ubuntu plan is enough).
Your own computer doesn't need to be on. Twice a day (05:30 and 17:30 Tbilisi
time) the server visits each store's product pages, saves prices, checks its
own health, publishes a health report, and backs up the database.

## Quick test on your own PC (5 minutes, optional)

Runs the real script against the live stores for 10 products, at the same slow
pace the server uses. Needs Python 3.11+ (python.org) and Git. In Windows Terminal:

```powershell
git clone https://github.com/Gluncho/price-helper   # sign in to GitHub when asked
cd price-helper
python -m pip install -r requirements.txt
$env:PRICEWATCH_CONTACT = "you@yourmail.com"
python -m pricewatch discover zoommer          # reads Zoommer's sitemaps (about 2 minutes)
python -m pricewatch refresh zoommer --limit 10
python -m pricewatch stats
python -m pricewatch search "iphone"
```

## Setup (once)

The repo stays private. The server gets its own key that GitHub lets read the
code and push the daily health reports.

1. Rent a server with **Ubuntu**. The provider gives you an IP address and a root password.
2. On Windows, open **Terminal** and connect: `ssh root@<server-ip>`
3. Create the user and its key, then print the key:

```bash
apt-get update -qq && apt-get install -y -qq git
adduser --disabled-password --gecos "" pricewatch
sudo -u pricewatch mkdir -p -m 700 /home/pricewatch/.ssh
sudo -u pricewatch ssh-keygen -t ed25519 -N '' -f /home/pricewatch/.ssh/id_ed25519
cat /home/pricewatch/.ssh/id_ed25519.pub
```

4. Copy the line it prints (starts with `ssh-ed25519`). On GitHub open the repo >
   **Settings > Deploy keys > Add deploy key**, paste it, tick **Allow write access**, save.
5. Back on the server, download the code and run setup with the project email:

```bash
sudo -iu pricewatch bash -c 'ssh-keyscan -q github.com >> ~/.ssh/known_hosts && git clone -q git@github.com:Gluncho/price-helper.git'
bash /home/pricewatch/price-helper/deploy/setup.sh your-project-email@example.com
```

That installs everything, runs the tests, and starts the **first full pass**:
one visit to every product, which takes most of a day because we go slowly on
purpose. When it finishes, the twice-daily schedule switches on by itself.

## Looking at the data

Connect with `ssh root@<server-ip>`, then:

```bash
sudo -iu pricewatch
cd price-helper && source .venv/bin/activate

python -m pricewatch stats                                   # how much is collected
python -m pricewatch search "pixel 11"                       # find a product in all stores
python -m pricewatch history https://zoommer.ge/...-p54361   # its price over time
python -m pricewatch verdict https://zoommer.ge/...-p54361   # is today's discount real?
cat reports/health/$(date +%F).md                            # today's health report
```

Verdicts need about 3 weeks of history before they say anything.

## Backups

The database is copied daily to `backups/` on the server (last 14 days kept),
and once a week the newest copy is pushed to the `db-backup` branch of this
repo, so the price history survives even if the server dies. Restore steps are
at the top of `deploy/offsite_backup.sh`.
