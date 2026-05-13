# Tech Deals Alert

Scrapes various sources (r/buildapcsales, r/techdeals, r/hardwareswap, and more), Slickdeals, eBay, and ServerPartDeals every 30 minutes. Stores deals in SQLite and serves a local dashboard with desktop notifications and a price watchlist/tracker.

## Setup

```
git clone https://github.com/nabilislam34/tech-deals-tracker.git
cd tech-deals-tracker
pip install -r requirements.txt
python main.py
```

Then open **http://localhost:5000**

## Features

- **Dashboard tabs**: All / Storage / GPU / CPU / RAM / Monitor / Laptop / Peripherals / Server / Other / Watchlist
- **Context-aware categorization** — 
- **Search** with sort by newest, price, or hottest
- **Hot** badge — deals with 500+ upvotes
- **New** badge — deals found in the last hour
- **Auto-refresh** every 2 minutes
- **Watch button** on every deal — click to track a specific item
- **Price watchlist** — get alerted when a tracked item hits a new low or your target price
- **Desktop notifications** (Windows):
  - Instant notif for any deal hitting 500+ upvotes
  - Hourly count of new deals
- **Email alerts** — configure SMTP in `settings.json` for price drop emails
- **CLI tool** — `deals -gpu`, `deals watch "RTX 4070" --price 350`, `deals watchlist`
- Deals older than 7 days are automatically purged

## Sources

| Source | Type |
|---|---|
| r/buildapcsales, r/techdeals, r/hardwareswap, r/homelabsales, r/GameDeals, r/deals | Reddit |
| Slickdeals | RSS keyword feeds |
| ServerPartDeals | Shopify API |
| eBay | Deals page |

## Auto-start on Windows login

Double-click `start_server.bat` to launch with a console, or `start_server_silent.bat` to run in the background.


## Email alerts

Edit `settings.json` with your SMTP credentials. For Gmail, create an App Password at myaccount.google.com/apppasswords (needs 2FA).

## Testing notifications

```
python -c "from notifier import send_digest; send_digest(force=True)"
```

## Config

Edit `config.py` to adjust:
- `SUBREDDITS` — add or remove subreddits
- `HOT_THRESHOLD` — upvote threshold for instant notification (default 500)
- `SCRAPE_INTERVAL_MIN` — how often to scrape in minutes (default 30)
- `MAX_DEAL_AGE_DAYS` — how long to keep deals before purging (default 7)
