#!/bin/bash
# Run IndianVoiceCommons on port 5001
echo "Starting IndianVoiceCommons..."
python3 indian_voice_commons/app.py &

# Run ArogyaCall IVR on port 5002
echo "Starting ArogyaCall IVR..."
python3 arogya_call/ivr_handler.py &
wait
