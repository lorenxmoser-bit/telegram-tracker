from flask import Flask, request
import requests
from user_agents import parse
from datetime import datetime

app = Flask(__name__)

BOT_TOKEN = 8667077467:AAHqo7WqlTar35dFQdK2YMw4CUx3b-xLr9E
CHAT_ID = 7473581473

def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": message})

@app.route('/track', methods=['GET', 'POST'])
def track():
    ip = request.remote_addr
    ua_string = request.headers.get('User-Agent', '')
    ua = parse(ua_string)

    device = "Mobile" if ua.is_mobile else "PC"
    browser = ua.browser.family
    os = ua.os.family
    ref = request.headers.get('Referer', '')
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Optional: get country from IP
    try:
        country = requests.get(f"http://ip-api.com/json/{ip}").json().get("country", "Unknown")
    except:
        country = "Unknown"

    # Optional: get page URL if sent via POST
    page = ''
    if request.method == 'POST':
        data = request.json
        if data:
            page = data.get('page', '')

    message = f"""
👀 New Visitor
IP: {ip}
Country: {country}
Device: {device}
Browser: {browser}
OS: {os}
Page: {page}
Referrer: {ref}
Time: {time}
"""

    send_telegram(message)
    return "Tracked"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)