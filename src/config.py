import os
from dotenv import load_dotenv

load_dotenv()

# === Secretos en .env ===
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")

# === No secretos (configurados aquí o por env) ===
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE", "https://openrouter.ai/api/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "mistralai/mistral-7b-instruct:free")

# Ruta absoluta a ffmpeg (requerido por pydub).
# Ejemplos:
#  - Windows: r"C:\ffmpeg\bin\ffmpeg.exe"
#  - Linux:   "/usr/bin/ffmpeg"
FFMPEG_PATH = os.getenv("FFMPEG_PATH", r"C:/ffmpeg-2025-03-20-git-76f09ab647-essentials_build/bin/ffmpeg.exe")

def _require(name: str, value: str) -> None:
    if not value:
        raise RuntimeError(f"Variable de entorno requerida no encontrada: {name}")

def validate_config() -> None:
    _require("TELEGRAM_BOT_TOKEN", TELEGRAM_BOT_TOKEN)
    _require("OPENROUTER_API_KEY", OPENROUTER_API_KEY)
    # OPENAI_API_BASE, MODEL_NAME y FFMPEG_PATH no son secretos, se permiten por defecto
