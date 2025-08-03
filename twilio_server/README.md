# Twilio WhatsApp Flask Server

Flask API untuk mengirim pesan WhatsApp via Twilio API. Dapat digunakan bersama ESP8266/ESP32 atau klien HTTP lainnya.

## Endpoint

**POST** `/send`

### Payload JSON:
```
{
  "message": "Pesan WhatsApp kamu",
  "to": "whatsapp:+628xxxxxxxxx"
}
```

## Environment Variables

- `TWILIO_SID`: SID dari Twilio
- `TWILIO_AUTH_TOKEN`: Auth Token dari Twilio

## Cara Deploy (Contoh Render)
- Build Command: `pip install -r requirements.txt`
- Start Command: `python app.py`
