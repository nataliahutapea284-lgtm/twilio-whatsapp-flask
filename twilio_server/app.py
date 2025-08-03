from flask import Flask, request, jsonify
from twilio.rest import Client
import os

app = Flask(__name__)

# Ganti dengan SID dan Auth Token Twilio kamu (disarankan pakai env vars)
account_sid = os.getenv('TWILIO_SID', 'ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxx')
auth_token = os.getenv('TWILIO_AUTH_TOKEN', 'your_auth_token')

twilio_client = Client(account_sid, auth_token)

@app.route('/')
def home():
    return "Twilio WhatsApp API Server Aktif ✅"

@app.route('/send', methods=['POST'])
def send_whatsapp():
    try:
        data = request.json
        message_text = data.get('message', 'Pesan kosong')
        recipient = data.get('to', 'whatsapp:+6281234567890')  # default nomor

        message = twilio_client.messages.create(
            from_='whatsapp:+14155238886',
            body=message_text,
            to=recipient
        )

        return jsonify({'status': 'sent', 'sid': message.sid})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
