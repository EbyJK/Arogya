# IndianHealthVoice — Open Source Regional Voice Dataset + Voice-based Health Helpline

## Features
- IndianVoiceCommons: Web app for collecting voice recordings in regional Indian languages with silence removal & admin approval.
- ArogyaCall: Interactive Voice Response (IVR) system with health tips and SMS fallback.
- Coqui TTS integration stub for future text-to-speech model training.

## Setup

1. Install Python 3.10+
2. Create and activate virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Run:
   - `python indian_voice_commons/app.py` for voice data collection
   - `python arogya_call/ivr_handler.py` for health IVR system
5. Add your Twilio credentials in `arogya_call/ivr_handler.py`
6. Use ngrok to expose localhost for Twilio webhook testing.

## Contributions Welcome!

---

## License
MIT License
