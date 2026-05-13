import calendar
import hashlib
import time
import requests
import feedparser
from bs4 import BeautifulSoup
from categorizer import categorize
from config import WEB_SOURCES, MAX_DEAL_AGE_DAYS

BROWSER_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}

SLICKDEALS_KEYWORDS = [
    "gpu", "graphics card", "rtx", "radeon rx",
    "ssd", "nvme ssd", "hdd hard drive",
    "cpu processor ryzen", "intel core",
    "ddr5 ram", "ddr4 ram",
    "gaming monitor", "oled monitor",
    "laptop deal", "gaming laptop",
    "mechanical keyboard", "gaming headset",
    "nas storage", "server rack",
    "amazon tech deal", "amazon lightning deal",
]
SD_RSS = "https://slickdeals.net/newsearch.php?mode=frontpage&searcharea=deals&searchin=first&rss=1&q={}"

_SD_CAT_MAP = {
    "video cards":            "gpu",
    "graphics cards":         "gpu",
    "hard drives & storage":  "storage",
    "solid state drives":     "storage",
    "ssds":                   "storage",
    "external hard drives":   "storage",
    "flash drives":           "storage",
    "memory":                 "ram",
    "ram":                    "ram",
    "processors":             "cpu",
    "cpus":                   "cpu",
    "monitors":               "monitor",
    "laptops":                "laptop",
    "notebooks":              "laptop",
    "gaming laptops":         "laptop",
    "keyboards":              "peripherals",
    "mice":                   "peripherals",
    "headsets":               "peripherals",
    "headphones":             "peripherals",
    "speakers":               "peripherals",
    "webcams":                "peripherals",
    "controllers":            "peripherals",
    "networking":             "server",
    "nas":                    "server",
    "servers":                "server",
    "desktops":               "other",
    "desktop computers":      "other",
    "mini pcs":               "other",
}


def _age_cutoff() -> int:
    return int(time.time()) - MAX_DEAL_AGE_DAYS * 86400


def _uid(url: str) -> str:
    return "web_" + hashlib.md5(url.encode()).hexdigest()[:12]


def _parse_ts(entry) -> int:
    for attr in ("published_parsed", "updated_parsed"):
        val = getattr(entry, attr, None)
        if val:
            try:
                return calendar.timegm(val)
            except Exception:
                pass
    return 0


def _sd_category(entry) -> str | None:
    tags = getattr(entry, "tags", []) or []
    for tag in tags:
        term = (tag.get("term") or "").lower().strip()
        if term in _SD_CAT_MAP:
            return _SD_CAT_MAP[term]
    return None


def _deal(title: str, url: str, source: str, created: int = 0, flair: str = "", sd_cat: str = None) -> dict:
    cat = sd_cat if sd_cat else categorize(title, flair)
    return {
        "id": _uid(url),
        "title": title,
        "url": url,
        "reddit_url": url,
        "score": 0,
        "created_utc": created if created else int(time.time()),
        "subreddit": source,
        "flair": flair,
        "category": cat,
    }


def fetch_slickdeals() -> list:
    cutoff = _age_cutoff()
    seen_urls = set()
    deals = []
    skipped_old = 0

    for kw in SLICKDEALS_KEYWORDS:
        url = SD_RSS.format(requests.utils.quote(kw))
        try:
            feed = feedparser.parse(url)
            for entry in feed.entries:
                if entry.link in seen_urls:
                    continue
                seen_urls.add(entry.link)
                ts = _parse_ts(entry)
                if ts and ts < cutoff:
                    skipped_old += 1
                    continue
                sd_cat = _sd_category(entry)
                d = _deal(entry.title, entry.link, "slickdeals", created=ts, sd_cat=sd_cat)
                if d["category"] != "other":
                    deals.append(d)
            time.sleep(0.5)
        except Exception as e:
            print(f"[web] slickdeals '{kw}' error: {e}")

    print(f"[web] slickdeals: {len(deals)} deals ({skipped_old} old skipped)")
    return deals


def fetch_serverpartdeals() -> list:
    pages = [
        "https://serverpartdeals.com/products.json?limit=50&sort_by=created-descending",
        "https://serverpartdeals.com/collections/manufacturer-recertified-drives/products.json?limit=50",
        "https://serverpartdeals.com/collections/used-bare-drives/products.json?limit=50",
    ]
    cutoff = _age_cutoff()
    seen = set()
    deals = []
    for url in pages:
        try:
            resp = requests.get(url, headers=BROWSER_HEADERS, timeout=15)
            resp.raise_for_status()
            for p in resp.json().get("products", []):
                handle = p.get("handle", "")
                if handle in seen:
                    continue
                seen.add(handle)
                title = p.get("title", "")
                ts = 0
                created_at = p.get("created_at", "")
                if created_at:
                    try:
                        from datetime import datetime, timezone
                        dt = datetime.fromisoformat(created_at.replace("Z", "+00:00"))
                        ts = int(dt.timestamp())
                    except Exception:
                        pass
                if ts and ts < cutoff:
                    continue
                deal_url = f"https://serverpartdeals.com/products/{handle}"
                deals.append(_deal(title, deal_url, "serverpartdeals", created=ts))
            time.sleep(1)
        except Exception as e:
            print(f"[web] serverpartdeals error: {e}")
    print(f"[web] serverpartdeals: {len(deals)} products")
    return deals


def fetch_ebay() -> list:
    urls = [
        "https://www.ebay.com/deals/tech",
        "https://www.ebay.com/deals/computers-tablets-network-hardware",
    ]
    seen = set()
    deals = []
    for url in urls:
        try:
            resp = requests.get(url, headers=BROWSER_HEADERS, timeout=15)
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, "lxml")
            for item in soup.select(
                ".dne-itemtile, [data-module='itemTile'], .itemtile, "
                ".srp-item, [data-testid='item-card']"
            ):
                title_el = item.select_one(".itemtile-title, .s-item__title, .title, h3, h2")
                link_el  = item.select_one("a[href]")
                if not (title_el and link_el):
                    continue
                title = title_el.get_text(strip=True)
                href  = link_el["href"]
                if not href.startswith("http"):
                    href = "https://www.ebay.com" + href
                if href in seen:
                    continue
                seen.add(href)
                deals.append(_deal(title, href, "ebay"))
            time.sleep(1)
        except Exception as e:
            print(f"[web] ebay error ({url}): {e}")
    print(f"[web] ebay: {len(deals)} deals")
    return deals


def fetch_all_web() -> list:
    all_deals = []
    if WEB_SOURCES.get("slickdeals"):
        all_deals.extend(fetch_slickdeals())
        time.sleep(2)
    if WEB_SOURCES.get("serverpartdeals"):
        all_deals.extend(fetch_serverpartdeals())
        time.sleep(2)
    if WEB_SOURCES.get("ebay"):
        all_deals.extend(fetch_ebay())
    return all_deals
