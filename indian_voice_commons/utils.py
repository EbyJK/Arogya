from pydub import AudioSegment, silence

def remove_silence(audio_path, min_silence_len=500, silence_thresh=-40):
    """
    Remove silence from the beginning and end of an audio file.
    Returns a pydub AudioSegment.
    """
    sound = AudioSegment.from_wav(audio_path)

    non_silent_ranges = silence.detect_nonsilent(sound, min_silence_len=min_silence_len, silence_thresh=silence_thresh)
    
    if not non_silent_ranges:
        return sound  # If nothing detected, return original

    # Extract only non-silent portion
    start_trim = non_silent_ranges[0][0]
    end_trim = non_silent_ranges[-1][1]
    trimmed_audio = sound[start_trim:end_trim]

    return trimmed_audio
