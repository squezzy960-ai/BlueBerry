import logging
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import database

logging.basicConfig(format="%(asctime)s - %(levelname)s - %(message)s", level=logging.INFO)
TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    database.add_user(user.id, user.username or "NoUsername")
    user_data = database.get_user(user.id)
    text = f"Привет, {user.mention_html()}! 🎮\n\nЯ — <b>BlueBerry</b>.\nТвой уровень: <b>{user_data[1]}</b>\nТвой баланс: <b>{user_data[0]}</b> монет 🪙"
    await update.message.reply_html(text)

def main():
    database.init_db()
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
