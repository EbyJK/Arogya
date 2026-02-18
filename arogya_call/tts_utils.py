# Simple TTS utility for generating audio files from text using gTTS
from gtts import gTTS
import os

def text_to_speech(text, lang, filename):
    tts = gTTS(text=text, lang=lang)
    tts.save(filename)
