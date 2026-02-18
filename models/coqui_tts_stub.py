import os
from TTS.api import TTS

def train_tts_model(data_path, output_path):
    """
    Train a TTS model using Coqui TTS from the given dataset.
    Expects audio files and metadata.csv (in LJSpeech format).
    """
    tts = TTS(
        model_name="tts_models/multilingual/multi-dataset/your_tts",
        progress_bar=True,
        gpu=False  # Set True if using GPU
    )

    # This downloads and saves the pretrained model
    tts.finetune(
        output_path=output_path,
        dataset_path=data_path,
        language="ta",  # Or "ml" for Malayalam, adjust accordingly
        use_tensorboard=True,
    )

if __name__ == "__main__":
    train_tts_model("training_data/", "output_model/")
