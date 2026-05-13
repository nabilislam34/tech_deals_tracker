import sys
import os
import threading
import time

# Force UTF-8 console output on Windows (avoids UnicodeEncodeError on arrows/emoji)
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# Ensure project root is on path when run from any working directory
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from apscheduler.schedulers.background import BackgroundScheduler
from database import init_db, purge_old_deals
from scraper import scrape_all
from notifier import send_digest
from config import SCRAPE_INTERVAL_MIN, MAX_DEAL_AGE_DAYS
import dashboard.app as dash_app


def start_flask():
    print("[main] Starting dashboard at http://localhost:5000")
    dash_app.run(debug=False)


def main():
    print("[main] Tech Deals Alert starting up…")
    init_db()

    # Start Flask in a background daemon thread
    flask_thread = threading.Thread(target=start_flask, daemon=True)
    flask_thread.start()
    time.sleep(1)  # give Flask a moment to bind

    # Purge stale deals on startup before first scrape
    purge_old_deals()

    # Run initial scrape immediately
    scrape_all()

    # Schedule recurring jobs
    scheduler = BackgroundScheduler()
    scheduler.add_job(scrape_all, "interval", minutes=SCRAPE_INTERVAL_MIN, id="scrape")
    scheduler.add_job(send_digest, "cron", minute=0, id="digest")
    scheduler.add_job(purge_old_deals, "cron", hour=4, minute=0, id="purge")  # 4am daily
    scheduler.start()

    print(f"[main] Scraping every {SCRAPE_INTERVAL_MIN} min. Deals older than {MAX_DEAL_AGE_DAYS}d are purged daily.")
    print("[main] Dashboard: http://localhost:5000  |  Press Ctrl+C to stop")

    try:
        while True:
            time.sleep(60)
    except (KeyboardInterrupt, SystemExit):
        print("\n[main] Shutting down…")
        scheduler.shutdown()


if __name__ == "__main__":
    main()
