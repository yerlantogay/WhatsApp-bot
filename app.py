from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from intents import recognize_intent
from responses import get_response

app = Flask(__name__)

@app.route("/whatsapp", methods=["POST"])
def whatsapp_reply():
    incoming_msg = request.values.get("Body", "")
    
    # Распознаём намерение
    intent = recognize_intent(incoming_msg)
    
    # Получаем ответ
    reply = get_response(intent, incoming_msg)

    # Отправляем ответ через Twilio
    resp = MessagingResponse()
    resp.message(reply)
    return str(resp)

if __name__ == "__main__":
    app.run(port=5000, debug=True)
