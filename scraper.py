import requests
import time
from categorizer import categorize
from database import insert_deal, get_unnotified_hot, mark_notified_hot
from config import SUBREDDITS, HOT_THRESHOLD
import notifier
from web_sources import fetch_all_web
from config import MAX_DEAL_AGE_DAYS

HEADERS = {"User-Agent": "TechDealsAlert/1.0 (Windows; personal use)"}
BASE_URL = "https://www.reddit.com/r/{}/new.json?limit=100"
AGE_CUTOFF_SEC = MAX_DEAL_AGE_DAYS * 86400


def fetch_subreddit(subreddit: str) -> list:
    url = BASE_URL.format(subreddit)
    try:
        resp = requests.get(url, headers=HEADERS, timeout=15)
        resp.raise_for_status()
        posts = resp.json()["data"]["children"]
        return [p["data"] for p in posts]
    except Exception as e:
        print(f"[scraper] Error fetching r/{subreddit}: {e}")
        return []


def scrape_all():
    print(f"[scraper] Running scrape at {time.strftime('%H:%M:%S')}")
    new_count = 0
    cutoff = time.time() - AGE_CUTOFF_SEC

    for sub in SUBREDDITS:
        posts = fetch_subreddit(sub)
        for post in posts:
            post_age = int(post.get("created_utc", 0))
            if post_age and post_age < cutoff:
                continue
            deal = {
                "id": post["id"],
                "title": post["title"],
                "url": post.get("url", ""),
                "reddit_url": "https://reddit.com" + post.get("permalink", ""),
                "score": post.get("score", 0),
                "created_utc": int(post.get("created_utc", 0)),
                "subreddit": post.get("subreddit", sub),
                "flair": post.get("link_flair_text") or "",
                "category": categorize(post["title"], post.get("link_flair_text") or ""),
            }
            if insert_deal(deal):
                new_count += 1
        time.sleep(2)

    web_deals = fetch_all_web()
    for deal in web_deals:
        if insert_deal(deal):
            new_count += 1

    hot_deals = get_unnotified_hot(HOT_THRESHOLD)
    for deal in hot_deals:
        notifier.send_hot_deal(deal)
        mark_notified_hot(deal["id"])

    from price_tracker import check_price_alerts
    check_price_alerts()

    print(f"[scraper] Done — {new_count} new deals inserted")
    return new_count
