import sys
sys.stdout.reconfigure(encoding="utf-8")

from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    CallbackQueryHandler,
    filters,
)

from handlers.download import handle_link, handle_buttons

# === ТОКЕН ===
BOT_TOKEN = "8586382515:AAGHXIQzKRUi7ykrh9mscRobnOaH88yUwYQ"


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_link))
    app.add_handler(CallbackQueryHandler(handle_buttons))

    print("✅ Бот запущен")
    app.run_polling()


if __name__ == "__main__":
    main()