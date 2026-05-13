import webbrowser
from database import count_new_deals
from config import DASHBOARD_PORT

try:
    from winotify import Notification, audio
    WINOTIFY_OK = True
except ImportError:
    WINOTIFY_OK = False
    print("[notifier] winotify not installed — notifications disabled")


APP_ID = "TechDealsAlert"
DASHBOARD_URL = f"http://localhost:{DASHBOARD_PORT}"


def _toast(title: str, body: str, url: str = DASHBOARD_URL):
    if not WINOTIFY_OK:
        print(f"[notifier] TOAST: {title} | {body}")
        return
    toast = Notification(
        app_id=APP_ID,
        title=title,
        msg=body,
        duration="short",
        launch=url,
    )
    toast.set_audio(audio.Default, loop=False)
    toast.show()


def send_hot_deal(deal: dict):
    price = _extract_price(deal["title"])
    price_str = f" — {price}" if price else ""
    _toast(
        title=f"🔥 Hot Deal: {deal['subreddit']}",
        body=deal["title"][:120] + price_str,
        url=deal["reddit_url"],
    )


def send_digest(force: bool = False):
    count = count_new_deals(since_seconds=3600)
    if count == 0 and not force:
        return
    label = "deal" if count == 1 else "deals"
    _toast(
        title=f"Tech Deals — {count} new {label} this hour",
        body="Click to open your deals dashboard",
        url=DASHBOARD_URL,
    )


def _extract_price(title: str) -> str:
    import re
    match = re.search(r"\$[\d,]+(?:\.\d{2})?", title)
    return match.group(0) if match else ""
