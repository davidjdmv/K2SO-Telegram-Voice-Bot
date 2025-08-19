import os
import logging
import tempfile
from telegram import Update
from telegram.ext import CallbackContext

from langchain.schema import SystemMessage, HumanMessage, AIMessage

from src.personality.system_prompt import system_prompt
from src.personality.quotes import get_k2so_quote
from src.personality.quick_replies import get_quick_reply
from src.utils.text import clean_ai_text
from src.audio.voice import generate_metallic_voice
from src.nlp.asr import speech_recognition_pipeline
from src.nlp.llm import get_llm

# Mantener la misma instancia y comportamiento del original
llm_model = get_llm()

async def process_user_message(text: str, context: CallbackContext) -> str:
    conv = context.user_data.get("conversation")
    if conv is None:
        conv = [SystemMessage(content=system_prompt)]
    conv.append(HumanMessage(content=text))

    # Llamada al modelo (sincrónica, conservando el patrón original)
    resp = llm_model.invoke(conv)
    ai_text = clean_ai_text(resp.content)
    conv.append(AIMessage(content=ai_text))
    context.user_data["conversation"] = conv

    # Conserva la concatenación doble del original
    return f"{ai_text} {get_k2so_quote()}" f"{ai_text} {get_k2so_quote()}"

async def start(update: Update, context: CallbackContext):
    await update.message.reply_text("¡Hola! Envíame un mensaje de texto o una nota de voz y te contestaré como K-2SO.")

async def handle_text(update: Update, context: CallbackContext):
    # Respuesta rápida en audio
    quick = get_quick_reply()
    quick_audio = generate_metallic_voice(quick)
    await update.message.reply_voice(voice=open(quick_audio, "rb"))
    os.remove(quick_audio)

    # Procesar con IA y enviar voz final
    user_text = update.message.text
    respuesta = await process_user_message(user_text, context)
    voice_file = generate_metallic_voice(respuesta)
    await update.message.reply_voice(voice=open(voice_file, "rb"))
    os.remove(voice_file)

async def handle_voice(update: Update, context: CallbackContext):
    # Respuesta rápida en audio
    quick = get_quick_reply()
    quick_audio = generate_metallic_voice(quick)
    await update.message.reply_voice(voice=open(quick_audio, "rb"))
    os.remove(quick_audio)

    # Descarga y conversión
    voice = update.message.voice
    tf = await context.bot.get_file(voice.file_id)
    with tempfile.NamedTemporaryFile(suffix=".ogg", delete=False) as tmp:
        await tf.download_to_drive(tmp.name)
        ogg_path = tmp.name

    wav_path = ogg_path.replace(".ogg", ".wav")

    from pydub import AudioSegment
    AudioSegment.from_file(ogg_path).export(wav_path, format="wav")
    os.remove(ogg_path)

    # Transcripción y respuesta
    texto = speech_recognition_pipeline(wav_path).get("text", "")
    respuesta = await process_user_message(texto, context)
    voice_file = generate_metallic_voice(respuesta)
    await update.message.reply_voice(voice=open(voice_file, "rb"))

    os.remove(wav_path)
    os.remove(voice_file)

async def error_handler(update: Update, context: CallbackContext):
    logging.error("Exception while handling an update:", exc_info=context.error)
    try:
        await update.message.reply_text("🤖 Se ha producido un error interno. Intenta de nuevo más tarde.")
    except Exception:
        pass
