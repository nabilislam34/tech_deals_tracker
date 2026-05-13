import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, render_template, jsonify, request
from database import (
    get_deals, get_stats,
    add_watched_item, get_watched_items, delete_watched_item, get_price_history
)
from config import DASHBOARD_PORT

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/deals")
def api_deals():
    category = request.args.get("category", "all")
    limit = int(request.args.get("limit", 300))
    deals = get_deals(category=category, limit=limit)
    return jsonify(deals)


@app.route("/api/stats")
def api_stats():
    return jsonify(get_stats())


# ── Watchlist routes ─────────────────────────────────────────────────────────

@app.route("/api/watchlist", methods=["GET"])
def api_watchlist_get():
    items = get_watched_items()
    for item in items:
        item["history"] = get_price_history(item["id"], limit=10)
    return jsonify(items)


@app.route("/api/watchlist", methods=["POST"])
def api_watchlist_add():
    data = request.get_json(force=True)
    label    = (data.get("label") or "").strip()
    keywords = (data.get("keywords") or "").strip()
    if not label or not keywords:
        return jsonify({"error": "label and keywords required"}), 400
    target = data.get("target_price")
    if target is not None:
        try:
            target = float(target)
        except (ValueError, TypeError):
            target = None
    email = (data.get("email") or "").strip() or None
    item_id = add_watched_item(label, keywords, target, email)
    return jsonify({"id": item_id, "ok": True})


@app.route("/api/watchlist/<int:item_id>", methods=["DELETE"])
def api_watchlist_delete(item_id):
    delete_watched_item(item_id)
    return jsonify({"ok": True})


@app.route("/api/watchlist/<int:item_id>/history")
def api_watchlist_history(item_id):
    return jsonify(get_price_history(item_id, limit=50))


def run(debug=False):
    app.run(host="0.0.0.0", port=DASHBOARD_PORT, debug=debug, use_reloader=False)
