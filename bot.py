import time
import requests

TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = 5092331271

def send_message(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": text})

def run():
    send_message("🔥 Bot deployed successfully on Render (24/7 live)")

    while True:
        try:
            send_message("✅ heartbeat: bot is alive")
            time.sleep(60 * 60 * 6)

        except Exception as e:
            send_message(f"⚠️ error: {e}")
            time.sleep(60)

if __name__ == "__main__":
    run()