
from flask import Flask, request
import requests

app = Flask(__name__)

BOT_TOKEN = 'YOUR_TELEGRAM_BOT_TOKEN'
CHANNEL_ID = 'YOUR_CHANNEL_ID'

@app.route('/', methods=['GET'])
def home():
    return "🤖 Bot is running!"

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    message = f"""
🚀 *New Signal Alert*

*Pair:* {data.get('pair')}
*Type:* {data.get('type').upper()}
*Entry:* {data.get('price')}
*SL:* {data.get('sl')}
*TP:* {data.get('tp')}
*R/R:* {data.get('rr')}
    """
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        'chat_id': CHANNEL_ID,
        'text': message,
        'parse_mode': 'Markdown'
    }
    response = requests.post(url, data=payload)
    return 'OK'
