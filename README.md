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
git clone https://github.com/Gluncho/price-helper
cd price-helper
python -m pip install -r requirements.txt
$env:PRICEWATCH_CONTACT = "you@yourmail.com"
python -m pricewatch discover zoommer          # reads Zoommer's sitemaps (about 2 minutes)
python -m pricewatch refresh zoommer --limit 10
python -m pricewatch stats
python -m pricewatch search "iphone"
```

## Setup (once)

1. Rent a server with **Ubuntu**. The provider gives you an IP address and a root password or SSH key.
2. On Windows, open **Terminal** and connect: `ssh root@<server-ip>`
3. Paste this, with your email (stores see it, so they can contact you):

```bash
curl -fsSL https://raw.githubusercontent.com/Gluncho/price-helper/main/deploy/setup.sh | bash -s -- you@yourmail.com
```

That installs everything, runs the tests, and starts the **first full pass**:
one visit to every product, which takes most of a day because we go slowly on
purpose. When it finishes, the twice-daily schedule switches on by itself.

4. Follow the last instructions the script prints (adding a deploy key on
   GitHub), so the server can publish health reports for the daily agent.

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

The database is copied daily to `backups/` (last 14 days kept). Copy that
folder off the server now and then: the price history is the whole value of
this project.
