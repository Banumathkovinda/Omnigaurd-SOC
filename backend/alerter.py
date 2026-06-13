import os
import time
import requests

# Configuration
# Replace these with your actual Telegram Bot Token and Chat ID
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "8720378176:AAHwuSJoU03lSnEA5dhZiH3Mr6uxiL8EvQY")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "8166961490")

API_URL = "http://127.0.0.1:5000/api/events"
POLL_INTERVAL = 10  # Seconds between checks

# Keep track of alerts we've already sent to avoid spam
seen_alert_ids = set()

def send_telegram_message(text):
    """Send a message to a Telegram chat."""
    if TELEGRAM_BOT_TOKEN == "YOUR_BOT_TOKEN_HERE" or TELEGRAM_CHAT_ID == "YOUR_CHAT_ID_HERE":
        print(f"[Alerter] Telegram credentials not configured. Would have sent:\n{text}\n")
        return
        
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": text,
        "parse_mode": "Markdown"
    }
    
    try:
        response = requests.post(url, json=payload)
        if response.status_code != 200:
            print(f"[Alerter] Failed to send message: {response.text}")
    except Exception as e:
        print(f"[Alerter] Error connecting to Telegram API: {e}")

def format_alert_message(alert):
    """Format an alert dictionary into a readable Markdown string."""
    icon = "🚨" if alert.get("severity") == "CRIT" else "⚠️"
    
    msg = f"{icon} *OmniGuard Alert*\n"
    msg += f"*Severity:* {alert.get('severity')}\n"
    msg += f"*Rule:* {alert.get('rule_name')}\n"
    msg += f"*Description:* {alert.get('message')}\n"
    msg += f"*Source IP:* {alert.get('source_ip')}\n"
    msg += f"*Time:* {alert.get('timestamp')}\n"
    return msg

def poll_alerts():
    """Poll the local API for new high-severity events."""
    try:
        response = requests.get(API_URL, timeout=5)
        if response.status_code != 200:
            return
            
        alerts = response.json()
        
        # Process from oldest to newest so they appear in correct order
        for alert in reversed(alerts):
            alert_id = alert.get("id")
            severity = alert.get("severity")
            
            # If we haven't seen this alert yet
            if alert_id not in seen_alert_ids:
                # Add to seen list (we add everything so we don't alert on old Low/Med either)
                seen_alert_ids.add(alert_id)
                
                # Only alert on HIGH or CRIT severity
                if severity in ["CRIT", "HIGH"]:
                    print(f"[Alerter] Triggering Telegram notification for {severity} alert (ID: {alert_id})")
                    message = format_alert_message(alert)
                    send_telegram_message(message)
                    
    except requests.exceptions.RequestException:
        print(f"[Alerter] Cannot connect to {API_URL}. Is api.py running?")

if __name__ == "__main__":
    print(f"[*] OmniGuard Telegram Alerter started.")
    print(f"[*] Polling {API_URL} every {POLL_INTERVAL} seconds...")
    print("-" * 50)
    
    # Send a startup test message
    send_telegram_message("✅ *OmniGuard Alerter Started*\nMonitoring system is online and connected successfully!")
    
    # Pre-load seen alerts on startup so we don't spam historical alerts
    try:
        res = requests.get(API_URL, timeout=5)
        if res.status_code == 200:
            for a in res.json():
                seen_alert_ids.add(a.get("id"))
            print(f"[*] Pre-loaded {len(seen_alert_ids)} historical alerts to prevent spam.")
    except Exception:
        pass
        
    while True:
        poll_alerts()
        time.sleep(POLL_INTERVAL)
