import sqlite3
import time
from config import DB_PATH, MAX_DEAL_AGE_DAYS


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_conn() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS deals (
                id TEXT PRIMARY KEY,
                title TEXT,
                url TEXT,
                reddit_url TEXT,
                score INTEGER,
                created_utc INTEGER,
                subreddit TEXT,
                category TEXT,
                flair TEXT,
                first_seen INTEGER,
                notified_hot INTEGER DEFAULT 0
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS watched_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                label TEXT NOT NULL,
                keywords TEXT NOT NULL,
                target_price REAL,
                notify_email TEXT,
                last_best_price REAL,
                last_alerted_price REAL,
                created_at INTEGER
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS price_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                watched_item_id INTEGER REFERENCES watched_items(id) ON DELETE CASCADE,
                deal_id TEXT,
                deal_title TEXT,
                price REAL,
                source TEXT,
                url TEXT,
                seen_at INTEGER
            )
        """)
        conn.commit()


def add_watched_item(label: str, keywords: str, target_price: float = None, notify_email: str = None) -> int:
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO watched_items (label, keywords, target_price, notify_email, created_at) VALUES (?,?,?,?,?)",
            (label, keywords, target_price, notify_email, int(time.time()))
        )
        conn.commit()
        return cur.lastrowid


def get_watched_items() -> list:
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM watched_items ORDER BY id").fetchall()
        return [dict(r) for r in rows]


def delete_watched_item(item_id: int):
    with get_conn() as conn:
        conn.execute("DELETE FROM watched_items WHERE id = ?", (item_id,))
        conn.commit()


def update_watch_price(item_id: int, best_price: float, alerted_price: float):
    with get_conn() as conn:
        conn.execute(
            "UPDATE watched_items SET last_best_price = ?, last_alerted_price = ? WHERE id = ?",
            (best_price, alerted_price, item_id)
        )
        conn.commit()


def add_price_history(watched_item_id: int, deal: dict, price: float):
    with get_conn() as conn:
        conn.execute(
            """INSERT INTO price_history
               (watched_item_id, deal_id, deal_title, price, source, url, seen_at)
               VALUES (?,?,?,?,?,?,?)""",
            (watched_item_id, deal["id"], deal["title"], price,
             deal["subreddit"], deal.get("url") or deal.get("reddit_url", ""),
             int(time.time()))
        )
        conn.commit()


def get_price_history(watched_item_id: int, limit: int = 20) -> list:
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT * FROM price_history WHERE watched_item_id = ? ORDER BY seen_at DESC LIMIT ?",
            (watched_item_id, limit)
        ).fetchall()
        return [dict(r) for r in rows]


def insert_deal(deal: dict) -> bool:
    with get_conn() as conn:
        existing = conn.execute("SELECT id FROM deals WHERE id = ?", (deal["id"],)).fetchone()
        if existing:
            conn.execute("UPDATE deals SET score = ? WHERE id = ?", (deal["score"], deal["id"]))
            conn.commit()
            return False
        deal["first_seen"] = int(time.time())
        conn.execute("""
            INSERT INTO deals (id, title, url, reddit_url, score, created_utc,
                               subreddit, category, flair, first_seen, notified_hot)
            VALUES (:id, :title, :url, :reddit_url, :score, :created_utc,
                    :subreddit, :category, :flair, :first_seen, 0)
        """, deal)
        conn.commit()
        return True


def _age_cutoff() -> int:
    return int(time.time()) - MAX_DEAL_AGE_DAYS * 86400


def get_deals(category: str = "all", limit: int = 100) -> list:
    cutoff = _age_cutoff()
    age_filter = "first_seen >= ? AND (created_utc = 0 OR created_utc >= ?)"
    with get_conn() as conn:
        if category == "all":
            rows = conn.execute(
                f"SELECT * FROM deals WHERE {age_filter} ORDER BY first_seen DESC LIMIT ?",
                (cutoff, cutoff, limit)
            ).fetchall()
        else:
            rows = conn.execute(
                f"SELECT * FROM deals WHERE category = ? AND {age_filter} ORDER BY first_seen DESC LIMIT ?",
                (category, cutoff, cutoff, limit),
            ).fetchall()
        return [dict(r) for r in rows]


def purge_old_deals() -> int:
    cutoff = _age_cutoff()
    with get_conn() as conn:
        cur = conn.execute(
            "DELETE FROM deals WHERE first_seen < ? OR (created_utc > 0 AND created_utc < ?)",
            (cutoff, cutoff)
        )
        conn.commit()
        n = cur.rowcount
    if n:
        print(f"[db] Purged {n} deals older than {MAX_DEAL_AGE_DAYS} days")
    return n


def count_new_deals(since_seconds: int = 3600) -> int:
    cutoff = int(time.time()) - since_seconds
    with get_conn() as conn:
        row = conn.execute(
            "SELECT COUNT(*) FROM deals WHERE first_seen >= ?", (cutoff,)
        ).fetchone()
        return row[0]


def get_unnotified_hot(threshold: int) -> list:
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT * FROM deals WHERE score >= ? AND notified_hot = 0",
            (threshold,),
        ).fetchall()
        return [dict(r) for r in rows]


def mark_notified_hot(deal_id: str):
    with get_conn() as conn:
        conn.execute("UPDATE deals SET notified_hot = 1 WHERE id = ?", (deal_id,))
        conn.commit()


def get_stats() -> dict:
    now = int(time.time())
    one_hour_ago = now - 3600
    cutoff = _age_cutoff()
    age_filter = "first_seen >= ? AND (created_utc = 0 OR created_utc >= ?)"
    with get_conn() as conn:
        total = conn.execute(
            f"SELECT COUNT(*) FROM deals WHERE {age_filter}", (cutoff, cutoff)
        ).fetchone()[0]
        new_count = conn.execute(
            "SELECT COUNT(*) FROM deals WHERE first_seen >= ?", (one_hour_ago,)
        ).fetchone()[0]
        cats = conn.execute(
            f"SELECT category, COUNT(*) as cnt FROM deals WHERE {age_filter} GROUP BY category",
            (cutoff, cutoff)
        ).fetchall()
        by_category = {r["category"]: r["cnt"] for r in cats}
    return {"total": total, "new_last_hour": new_count, "by_category": by_category}
