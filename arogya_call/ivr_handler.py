from flask import Flask, request, Response
from twilio.twiml.voice_response import VoiceResponse
from twilio.rest import Client
from arogya_call.sms_handler import send_sms

app = Flask(__name__)

# Twilio credentials (set your own in environment or replace here)
ACCOUNT_SID = 'your_twilio_sid'
AUTH_TOKEN = 'your_twilio_auth_token'
TWILIO_NUMBER = '+1234567890'  # Your Twilio phone number
client = Client(ACCOUNT_SID, AUTH_TOKEN)

@app.route("/voice", methods=['POST'])
def voice():
    response = VoiceResponse()
    gather = response.gather(num_digits=1, action='/handle-key', method='POST')
    gather.say("Welcome to Arogya Call. Press 1 for Fever advice, 2 for Child health tips.")
    return Response(str(response), mimetype='text/xml')

@app.route("/handle-key", methods=['POST'])
def handle_key():
    digit = request.form.get('Digits')
    from_number = request.form.get('From')
    response = VoiceResponse()

    if digit == '1':
        response.say("Fever advice is playing now.")
        response.play('/audio/tamil/fever_tip.wav')
        send_sms(client, from_number, "Fever advice: Drink plenty of fluids and consult a doctor if fever persists.")
    elif digit == '2':
        response.say("Child health tips are playing now.")
        response.play('/audio/tamil/child_tip.wav')
        send_sms(client, from_number, "Child health tip: Ensure vaccinations are up to date.")
    else:
        response.say("Invalid input. Goodbye.")
    return Response(str(response), mimetype='text/xml')

if __name__ == '__main__':
    app.run(port=5002, debug=True)
