from flask import Flask, request
import requests

app = Flask(__name__)

TOKEN = "8622889996:AAGPHeCmGWAG3WDrNRklrMfRJ1oBDkl19MI"
CHAT_ID = "6895960747"

def enviar(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json

    if data and "message" in data:
        mensagem = data["message"]
    else:
        mensagem = "SINAL RECEBIDO"

    enviar(mensagem)
    return {"ok": True}

app.run(host="0.0.0.0", port=5000)