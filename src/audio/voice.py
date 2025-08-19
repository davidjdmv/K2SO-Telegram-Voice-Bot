import numpy as np
import scipy.io.wavfile as wav
from gtts import gTTS
from pydub import AudioSegment

from src.config import FFMPEG_PATH

# Configurar FFmpeg para pydub si se define una ruta explícita
if FFMPEG_PATH:
    AudioSegment.converter = FFMPEG_PATH

def generate_metallic_voice(text: str) -> str:
    """
    Genera voz metálica a partir de texto y devuelve la ruta del archivo .ogg final.
    Mantiene la misma lógica original: gTTS -> WAV -> modulación + clipping -> OGG.
    """
    # TTS a MP3
    tts = gTTS(text=text, lang='es')
    tts.save("temp_input.mp3")

    # MP3 -> WAV
    audio = AudioSegment.from_mp3("temp_input.mp3")
    audio.export("temp_full.wav", format="wav")

    # Procesado DSP (modulación sinusoidal + limitador suave)
    rate, data = wav.read("temp_full.wav")
    if getattr(data, "ndim", 1) > 1:
        data = np.mean(data, axis=1).astype(np.int16)

    t = np.linspace(0, len(data) / rate, num=len(data), endpoint=False)
    modulator = np.sin(2 * np.pi * 80 * t)
    modulated = data * modulator
    clipped = np.clip(modulated, -14000, 14000)
    normed = (clipped / np.max(np.abs(clipped))) * 32767
    distorted = normed.astype(np.int16)

    wav.write("processed_full.wav", rate, distorted)
    final = AudioSegment.from_wav("processed_full.wav")
    final.export("response_voice.ogg", format="ogg")

    return "response_voice.ogg"
