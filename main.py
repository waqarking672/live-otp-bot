import os
import time
import requests
from telegram import Bot

# ================== CONFIG (SIRF YAHAN EDIT KARO) ==================
BOT_TOKEN = "8482241042:AAEAiSlVTyzS6AOq3Uuh4P5yjr0yzwzhDXU"  # <- صرف یہاں token لگائیں
CHAT_ID = "1003149147454"                 # <- آپ کے group کا ID
API_URL = "https://arslan-apis.vercel.app/more/liveotp"
CHECK_INTERVAL = 5  # seconds (ہر 5 سیکنڈ میں API چیک کرے گا)
# ==================================================================

bot = Bot(token=BOT_TOKEN)
last_otp = None

def get_live_otp():
    try:
        r = requests.get(API_URL, timeout=10)
        if r.status_code == 200:
            data = r.json()
            return data
    except Exception as e:
        print("API Error:", e)
    return None

def format_message(data):
    msg = "📩 *New OTP Received*\n\n"
    for key, value in data.items():
        msg += f"*{key.capitalize()}* : `{value}`\n"
    msg += "\n_Powered by E3 HACKER_"
    return msg

def main():
    global last_otp
    print("🤖 Live OTP Bot Started...")

    while True:
        data = get_live_otp()
        if data:
            current_otp = str(data)

            if current_otp != last_otp:
                last_otp = current_otp
                message = format_message(data)

                try:
                    bot.send_message(
                        chat_id=CHAT_ID,
                        text=message,
                        parse_mode="Markdown"
                    )
                    print("✅ OTP Sent to Group")
                except Exception as e:
                    print("Telegram Error:", e)

        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    main()
