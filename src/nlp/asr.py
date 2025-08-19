from transformers import pipeline

# Pipeline de reconocimiento de voz (español)
speech_recognition_pipeline = pipeline(
    "automatic-speech-recognition",
    model="jonatasgrosman/wav2vec2-large-xlsr-53-spanish"
)
