# K-2SO Telegram Voice Bot (modular)

Este proyecto es un ejemplo de cómo las tecnologías de IA generativa, reconocimiento de voz y síntesis de voz pueden integrarse para crear experiencias de usuario únicas y funcionales. ¡Atrévete a explorarlo!

**Descripción:** Asistente conversacional avanzado diseñado para simular la personalidad del droide de seguridad y combate de la serie KX, **K-2SO**, del universo de Star Wars, que interactúa por Telegram (texto y voz), transcribe audio localmente (ASR con `transformers`) y responde con voz metálica sintetizada y modulada. LLM servido vía OpenRouter. 

**K-2SO AI Telegram Bot** es un sistema conversacional avanzado diseñado para simular la personalidad del droide de seguridad y combate de la serie KX, **K-2SO**, del universo de Star Wars. Este proyecto tecnológico utiliza una arquitectura modular y escalable, implementando una **interfaz de usuario local** (en desarrollo para Raspberry Pi) que interactúa con un **bot de Telegram** para procesar tanto mensajes de texto como notas de voz.

La esencia del bot radica en la integración de múltiples tecnologías de vanguardia:

-   **Procesamiento de Lenguaje Natural (PLN):** Un **Large Language Model (LLM)** alojado en OpenRouter.ai (mistralai/mistral-7b-instruct:free) permite al bot entender, contextualizar y generar respuestas coherentes y alineadas con la personalidad de K-2SO.
-   **Reconocimiento de Voz Automático (ASR):** Utiliza una *pipeline* de la librería `transformers` (modelo `jonatasgrosman/wav2vec2-large-xlsr-53-spanish`) para transcribir notas de voz, permitiendo una comunicación fluida..
-   **Síntesis de Voz (TTS):** Transforma el texto de las respuestas del LLM en audio. Se aplica una **modulación de frecuencia** y **distorsión** para replicar la característica voz metálica de K-2SO, añadiendo un toque de inmersión.
-   **Integración de Telegram:** Construido sobre la API de `python-telegram-bot`, el sistema maneja comandos, mensajes de texto y notas de voz, respondiendo de manera asíncrona para una experiencia de usuario optimizada.

El bot no solo responde con información, sino que se adhiere estrictamente a su **"lore"** de droide de combate: sus respuestas son directas, breves y a menudo imbuyen un sarcasmo funcional, diseñado para la intimidación y la eficiencia.

## ✨ Características Técnicas

-   **Arquitectura Modular:** El código está organizado en módulos (`main.py`, `handlers.py`, `audio.py`, `personality.py`) para una mejor **mantenibilidad** y **escalabilidad**.
-   **Gestión de Variables de Entorno:** Utiliza archivos `.env` y la librería `python-dotenv` para la gestión segura de **claves de API y tokens**, protegiendo la información sensible.
-   **Transmisión de Mensajes:** Los mensajes de texto y voz se gestionan a través de *handlers* de Telegram. Las notas de voz son transcritas en tiempo real y la respuesta es generada como audio.
-   **Procesamiento de Audio:** La voz de respuesta se genera en un formato WAV y se somete a un **filtrado digital** para producir el efecto metálico característico, antes de ser exportada a formato Ogg para optimizar su transmisión en Telegram.
-   **Historial de Conversación:** Mantiene el contexto de la conversación utilizando el `user_data` de `python-telegram-bot`, permitiendo un diálogo más coherente y prolongado.


## 🧠 Arquitectura
**Entrada**: Telegram (texto/voz)  
**ASR local**: `transformers` (`wav2vec2` español)  
**LLM**: OpenRouter (endpoint OpenAI-compatible)  
**TTS + DSP**: `gTTS` + modulación/limitación → voz metálica (.ogg)  
**Salida**: audio con estilo K-2SO

## 🗂️ Estructura
```
src/
  app.py                # entrypoint
  config.py             # configuración y variables (OPENAI_API_BASE, MODEL_NAME, FFMPEG_PATH)
  utils/text.py         # limpieza de texto
  personality/*         # prompt, frases icónicas, quick replies
  audio/voice.py        # TTS + efecto metálico
  nlp/llm.py            # cliente LLM (OpenRouter)
  nlp/asr.py            # pipeline ASR local
  bot/handlers.py       # handlers de Telegram y flujo
scripts/run_local.*     # lanzadores
```

## 🔐 Variables
Usa `.env` **solo para secretos**:
- `TELEGRAM_BOT_TOKEN`
- `OPENROUTER_API_KEY`

> **No secretos** (se configuran en `src/config.py`):
- `OPENAI_API_BASE` (por defecto `https://openrouter.ai/api/v1`)
- `MODEL_NAME` (p.ej. `mistralai/mistral-7b-instruct:free`)
- `FFMPEG_PATH` (ruta a ffmpeg; Windows: `C:\ffmpeg\bin\ffmpeg.exe`)

### Crear `.env`
Copia `.env.example` a `.env` y completa:
```
TELEGRAM_BOT_TOKEN="TU_TOKEN_DE_TELEGRAM"
OPENROUTER_API_KEY="TU_API_KEY_DE_OPENROUTER"
```

## ▶️ Cómo ejecutar
1) Crear venv e instalar deps:
```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2) Instalar **FFmpeg**  
- Linux: `sudo apt-get install ffmpeg`  
- Windows: descarga build y define `FFMPEG_PATH` en `src/config.py`

3) Lanzar:
```bash
# Linux/macOS
bash scripts/run_local.sh
# Windows
scripts\run_local.bat
```

## 🚀 Subir con GitHub Desktop
1. **File → New repository…** (nombre: `K2SO-Telegram-Voice-Bot`)  
2. Copia todos los archivos dentro de esa carpeta.  
3. En “Changes”, mensaje: `feat: initial modular commit`.  
4. **Commit to main** → **Publish repository** (elige público/privado).  
5. **Nunca** subas `.env`.

## 🛰️ Detalles técnicos
- **ASR local** con `wav2vec2` español (minimiza latencia/red).  
- **LLM** por OpenRouter (API OpenAI-compatible).  
- **TTS** con `gTTS` + DSP (modulación sinusoidal y limitación de picos) para timbre metálico.  
- **Estilo K-2SO** regido por `system_prompt` (frases cortas, sarcasmo táctico).  
- **Observabilidad** vía logging.

## 🧪 Troubleshooting
- `Variable de entorno requerida no encontrada` → falta en `.env`.  
- Audio sin efecto → revisa `FFMPEG_PATH` y permisos de archivos temporales.  
- ASR vacío/lento → recursos de CPU/RAM; considera modelos más ligeros o Whisper.cpp.  
- Rate limit LLM → cambia `MODEL_NAME` o aplica backoff (no incluido para mantener lógica original).

## 🔧 Posibles Mejoras
- Implementación de la interfaz local con Raspberry Pi para manejar el micrófono y la salida de voz en un entorno físico para interacción en tiempo real.
- Optimización de los modelos de IA para reducir la latencia de respuesta (manejo de LLM local).
- Implementación de una base de datos para persistir el historial de conversaciones y mejorar la memoria del bot.
- Adición de más pipelines de procesamiento de lenguaje para tareas específicas, como traducción o análisis de sentimientos.
- Creación de un Docker container para facilitar el despliegue en cualquier servidor.
- Creación de avatar e interfaz con usuario para mejorar experiencia y reacciones del bot

## 📜 Licencia
MIT

