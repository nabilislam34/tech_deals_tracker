import re
import sys
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from database import (
    get_watched_items, get_deals, update_watch_price,
    add_price_history, get_price_history
)
import notifier
import email_notifier

PRICE_RE = re.compile(r"\$([\d,]+(?:\.\d{2})?)")


def extract_price(title: str) -> float | None:
    m = PRICE_RE.search(title)
    if not m:
        return None
    try:
        return float(m.group(1).replace(",", ""))
    except ValueError:
        return None


def _matches(deal: dict, keywords: list[str]) -> bool:
    text = deal["title"].lower()
    return any(kw.strip().lower() in text for kw in keywords)


def check_price_alerts():
    watched = get_watched_items()
    if not watched:
        return

    all_deals = get_deals(category="all", limit=500)

    for item in watched:
        keywords = [k.strip() for k in item["keywords"].split(",") if k.strip()]
        if not keywords:
            continue

        # Find all matching deals with a parseable price
        matches = []
        for deal in all_deals:
            if _matches(deal, keywords):
                price = extract_price(deal["title"])
                if price and price > 0:
                    matches.append((price, deal))

        if not matches:
            continue

        matches.sort(key=lambda x: x[0])
        best_price, best_deal = matches[0]

        last_best  = item["last_best_price"]
        target     = item["target_price"]
        last_alert = item["last_alerted_price"]

        is_new_low     = last_best is None or best_price < last_best
        hits_target    = target is not None and best_price <= target
        already_alerted = last_alert is not None and abs(best_price - last_alert) < 0.01

        should_alert = (is_new_low or hits_target) and not already_alerted

        if is_new_low:
            add_price_history(item["id"], best_deal, best_price)

        if should_alert:
            prev = last_best
            update_watch_price(item["id"], best_price, best_price)
            _send_alerts(item, best_deal, best_price, prev)
        elif is_new_low:
            # Update stored best price silently (no notification needed yet)
            update_watch_price(item["id"], best_price, last_alert)


def _send_alerts(item: dict, deal: dict, price: float, prev_price: float | None):
    label    = item["label"]
    deal_url = deal.get("url") or deal.get("reddit_url", "")
    source   = deal.get("subreddit", "")
    title    = deal["title"]

    prev_str = f"${prev_price:.2f}" if prev_price else "first time seen"
    drop_str = ""
    if prev_price and prev_price > price:
        pct = round((prev_price - price) / prev_price * 100, 1)
        drop_str = f" (↓{pct}%)"

    # Desktop toast
    notifier._toast(
        title=f"💰 Price Drop: {label}",
        body=f"${price:.2f}{drop_str} — was {prev_str}\n{title[:100]}",
        url=deal_url,
    )

    # Email
    if item.get("notify_email"):
        email_notifier.send_price_alert(
            to_email=item["notify_email"],
            item_label=label,
            deal_title=title,
            price=price,
            prev_price=prev_price,
            deal_url=deal_url,
            source=source,
        )

    print(f"[tracker] Alert: {label} now ${price:.2f}{drop_str}")
