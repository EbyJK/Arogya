def send_sms(client, to_number, message):
    TWILIO_NUMBER = '+1234567890'  # Your Twilio phone number

    try:
        client.messages.create(
            body=message,
            from_=TWILIO_NUMBER,
            to=to_number
        )
        print(f"SMS sent to {to_number}")
    except Exception as e:
        print(f"Failed to send SMS: {e}")
