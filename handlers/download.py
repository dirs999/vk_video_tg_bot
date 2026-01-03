from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

from core.downloader import start_download, stop_download, get_progress
from utils.links import is_vk_link


async def handle_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return

    url = update.message.text.strip()

    if not is_vk_link(url):
        await update.message.reply_text("Это не ссылка VK Video")
        return

    chat_id = update.effective_chat.id

    start_download(chat_id, url)

    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("📊 Процент", callback_data="progress"),
            InlineKeyboardButton("⛔ Стоп", callback_data="stop"),
        ]
    ])

    await update.message.reply_text(
        "⬇️ Загрузка началась",
        reply_markup=keyboard
    )


async def handle_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    chat_id = query.message.chat.id

    if query.data == "progress":
        percent = get_progress(chat_id)
        await query.message.reply_text(f"📊 Загружено: {percent:.1f}%")

    elif query.data == "stop":
        stop_download(chat_id)
        await query.message.reply_text("⛔ Загрузка остановлена")
