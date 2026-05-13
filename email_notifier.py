import json
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

SETTINGS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "settings.json")


def _load_settings() -> dict:
    try:
        with open(SETTINGS_PATH) as f:
            return json.load(f)
    except Exception:
        return {}


def is_configured() -> bool:
    s = _load_settings()
    return bool(s.get("smtp_user") and s.get("smtp_password") and s.get("from_email"))


def send_price_alert(to_email: str, item_label: str, deal_title: str,
                     price: float, prev_price: float, deal_url: str, source: str):
    s = _load_settings()
    if not is_configured():
        print(f"[email] Not configured — skipping email to {to_email}")
        return

    to = to_email or s.get("default_to_email", "")
    if not to:
        print("[email] No recipient — skipping")
        return

    drop_pct = ""
    if prev_price and prev_price > price:
        pct = round((prev_price - price) / prev_price * 100, 1)
        drop_pct = f" (↓{pct}% from ${prev_price:.2f})"

    subject = f"Price Drop Alert: {item_label} — ${price:.2f}{drop_pct}"

    html = f"""
<html><body style="font-family:sans-serif;background:#0d1117;color:#c9d1d9;padding:24px;">
  <h2 style="color:#3fb950;">💰 Price Drop: {item_label}</h2>
  <table style="border-collapse:collapse;width:100%;max-width:600px;">
    <tr><td style="padding:8px;color:#8b949e;">New price</td>
        <td style="padding:8px;font-size:22px;font-weight:700;color:#3fb950;">${price:.2f}</td></tr>
    <tr><td style="padding:8px;color:#8b949e;">Previous low</td>
        <td style="padding:8px;">${prev_price:.2f if prev_price else "—"}</td></tr>
    <tr><td style="padding:8px;color:#8b949e;">Deal</td>
        <td style="padding:8px;">{deal_title}</td></tr>
    <tr><td style="padding:8px;color:#8b949e;">Source</td>
        <td style="padding:8px;">{source}</td></tr>
  </table>
  <br>
  <a href="{deal_url}" style="background:#238636;color:#fff;padding:10px 20px;
     text-decoration:none;border-radius:6px;display:inline-block;">View Deal →</a>
  <p style="margin-top:24px;color:#484f58;font-size:12px;">
    Sent by Tech Deals Alert · <a href="http://localhost:5000" style="color:#58a6ff;">Open Dashboard</a>
  </p>
</body></html>"""

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"]    = s["from_email"]
    msg["To"]      = to
    msg.attach(MIMEText(html, "html"))

    try:
        with smtplib.SMTP(s["smtp_host"], s["smtp_port"], timeout=15) as server:
            server.ehlo()
            server.starttls()
            server.login(s["smtp_user"], s["smtp_password"])
            server.sendmail(s["from_email"], [to], msg.as_string())
        print(f"[email] Sent price alert to {to}: {item_label} ${price:.2f}")
    except Exception as e:
        print(f"[email] Failed to send to {to}: {e}")
