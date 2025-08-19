import logging
from telegram.ext import Application, MessageHandler, CommandHandler, filters

from src.config import TELEGRAM_BOT_TOKEN, validate_config
from src.bot.handlers import start, handle_text, handle_voice, error_handler

def main() -> None:
    validate_config()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    app.add_handler(MessageHandler(filters.VOICE, handle_voice))
    app.add_error_handler(error_handler)

    logging.info("🤖 Bot de Telegram en ejecución...")
    app.run_polling()

if __name__ == "__main__":
    main()
