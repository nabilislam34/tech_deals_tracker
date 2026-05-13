# Usage: deals [-category] [-n N] [--sort price|new|hot] [search term]
#   deals -hdd
#   deals -gpu --sort price
#   deals -storage -n 20
#   deals rtx 4070
import sys
import os
import re
import argparse

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from database import (
    get_deals, init_db,
    add_watched_item, get_watched_items, delete_watched_item, get_price_history
)


PRICE_RE = re.compile(r"\$[\d,]+(?:\.\d{2})?")

CATEGORY_ALIASES = {
    "hdd": "storage", "ssd": "storage", "storage": "storage", "drive": "storage",
    "gpu": "gpu", "graphics": "gpu", "video": "gpu",
    "cpu": "cpu", "processor": "cpu",
    "ram": "ram", "memory": "ram",
    "monitor": "monitor", "display": "monitor", "screen": "monitor",
    "laptop": "laptop", "notebook": "laptop",
    "peripheral": "peripherals", "peripherals": "peripherals",
    "keyboard": "peripherals", "mouse": "peripherals", "headset": "peripherals",
    "server": "server", "nas": "server", "rack": "server",
}

SOURCE_COLORS = {
    "buildapcsales":  "\033[94m",
    "techdeals":      "\033[94m",
    "hardwareswap":   "\033[96m",
    "homelabsales":   "\033[95m",
    "GameDeals":      "\033[93m",
    "slickdeals":     "\033[91m",
    "newegg":         "\033[93m",
    "serverpartdeals":"\033[92m",
    "ebay":           "\033[31m",
}

RESET  = "\033[0m"
BOLD   = "\033[1m"
DIM    = "\033[2m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
RED    = "\033[91m"
CYAN   = "\033[96m"


def extract_price(title: str):
    m = PRICE_RE.search(title)
    if not m:
        return None
    return float(m.group(0).replace("$", "").replace(",", ""))


def price_str(title: str) -> str:
    m = PRICE_RE.search(title)
    return m.group(0) if m else "     "


def time_ago(ts: int) -> str:
    import time
    diff = int(time.time()) - ts
    if diff < 60:    return f"{diff}s"
    if diff < 3600:  return f"{diff//60}m"
    if diff < 86400: return f"{diff//3600}h"
    return f"{diff//86400}d"


def source_badge(source: str) -> str:
    color = SOURCE_COLORS.get(source, "\033[37m")
    return f"{color}[{source}]{RESET}"


def print_deals(deals, search_term=None):
    if not deals:
        print(f"{DIM}No deals found.{RESET}")
        return

    print(f"\n{BOLD}{'PRICE':>8}  {'AGE':>4}  {'VOTES':>5}  {'SOURCE':<20}  TITLE{RESET}")
    print("─" * 100)

    for d in deals:
        price  = price_str(d["title"])
        age    = time_ago(d["first_seen"])
        score  = d["score"]
        source = d["subreddit"]
        title  = d["title"]

        if search_term and search_term.lower() not in title.lower():
            continue

        if len(title) > 80:
            title = title[:79] + "…"

        hot_flag  = f"{RED}*{RESET}" if score >= 500 else "  "
        score_str = f"{score:>5}" if score > 0 else f"{DIM}{'web':>5}{RESET}"
        price_col = f"{GREEN}{price:>8}{RESET}" if "$" in price else f"{DIM}{'?':>8}{RESET}"
        src_col   = source_badge(source)

        print(f"{price_col}  {DIM}{age:>4}{RESET}  {score_str}  {src_col:<30}  {hot_flag}{title}")

    print()


def cmd_watch(args):
    if not args:
        print(f"{DIM}Usage: deals watch \"Label\" [--keywords \"kw1,kw2\"] [--price N] [--email addr]{RESET}")
        return
    p = argparse.ArgumentParser(prog="deals watch", add_help=False)
    p.add_argument("label", nargs="?", default="")
    p.add_argument("--keywords", "-k", default="")
    p.add_argument("--price", type=float, default=None)
    p.add_argument("--email", default="")
    a = p.parse_args(args)
    label    = a.label.strip()
    keywords = a.keywords.strip() or label
    if not label:
        print(f"{DIM}Provide a label, e.g.: deals watch \"RTX 4070\" --price 450{RESET}")
        return
    item_id = add_watched_item(label, keywords, a.price or None, a.email or None)
    print(f"{GREEN}Tracking:{RESET} [{item_id}] {label!r}  keywords={keywords!r}  "
          f"target={'$'+str(a.price) if a.price else 'any drop'}  "
          f"email={a.email or 'desktop only'}")


def cmd_watchlist():
    items = get_watched_items()
    if not items:
        print(f"{DIM}No items tracked. Use: deals watch \"Item Name\"{RESET}")
        return
    print(f"\n{BOLD}{'ID':>3}  {'BEST PRICE':>10}  {'TARGET':>8}  {'LABEL':<25}  {'KEYWORDS'}{RESET}")
    print("─" * 90)
    for it in items:
        bp = f"${it['last_best_price']:.2f}" if it['last_best_price'] else DIM+"—"+RESET
        tg = f"${it['target_price']:.2f}" if it['target_price'] else DIM+"any"+RESET
        print(f"{it['id']:>3}  {bp:>10}  {tg:>8}  {it['label']:<25}  {it['keywords']}")
    print()


def cmd_unwatch(args):
    if not args:
        print(f"{DIM}Usage: deals unwatch <ID>{RESET}")
        return
    try:
        item_id = int(args[0])
    except ValueError:
        print(f"Invalid ID: {args[0]}")
        return
    items = get_watched_items()
    item = next((i for i in items if i["id"] == item_id), None)
    if not item:
        print(f"No watched item with ID {item_id}")
        return
    delete_watched_item(item_id)
    print(f"{GREEN}Removed:{RESET} [{item_id}] {item['label']}")


def main():
    init_db()

    if len(sys.argv) > 1:
        sub = sys.argv[1].lower()
        if sub == "watch":
            cmd_watch(sys.argv[2:])
            return
        if sub in ("watchlist", "watching", "tracked"):
            cmd_watchlist()
            return
        if sub == "unwatch":
            cmd_unwatch(sys.argv[2:])
            return

    argv = sys.argv[1:]
    new_argv = []
    for arg in argv:
        if arg.startswith("-") and not arg.startswith("--") and len(arg) > 1 and not arg[1:].isdigit():
            possible_cat = arg.lstrip("-").lower()
            if possible_cat in CATEGORY_ALIASES:
                new_argv.extend(["--category", possible_cat])
                continue
        new_argv.append(arg)

    parser = argparse.ArgumentParser(
        prog="deals",
        description="Tech deals CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Examples:\n  deals -hdd\n  deals -gpu --sort price\n  deals rtx 4070"
    )
    parser.add_argument("search", nargs="*", help="Search term")
    parser.add_argument("--category", "-c", default="all",
                        help="Category: hdd/ssd/storage, gpu, cpu, ram, monitor, laptop, peripherals, server")
    parser.add_argument("--sort", "-s", default="new",
                        choices=["new", "price", "hot"],
                        help="Sort by: new, price, hot")
    parser.add_argument("-n", type=int, default=30, help="Number of results (default 30)")

    args = parser.parse_args(new_argv)

    cat_key = CATEGORY_ALIASES.get(args.category.lower(), args.category.lower())
    if cat_key == args.category.lower() and cat_key not in ("all",) + tuple(CATEGORY_ALIASES.values()):
        cat_key = "all"

    deals = get_deals(category=cat_key, limit=500)

    search_term = " ".join(args.search) if args.search else None
    if search_term:
        deals = [d for d in deals if search_term.lower() in d["title"].lower()]

    if args.sort == "price":
        deals.sort(key=lambda d: extract_price(d["title"]) or 99999)
    elif args.sort == "hot":
        deals.sort(key=lambda d: d["score"], reverse=True)

    deals = deals[:args.n]

    label = cat_key if cat_key != "all" else "all categories"
    sort_label = {"new": "newest", "price": "cheapest", "hot": "hottest"}[args.sort]
    print(f"{BOLD}Tech Deals{RESET} — {label} — {sort_label} — showing {len(deals)}")

    print_deals(deals, search_term=None)


if __name__ == "__main__":
    main()
