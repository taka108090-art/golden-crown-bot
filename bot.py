import os
from threading import Thread
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot Live!"

def run_flask():
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("SUBSCRIBE TELEGRAM", url="https://t.me/GOLDEN_CROWN_PROMOTE_BOT")]]
    await update.message.reply_text("Welcome to GOLDEN CROWN 👑", reply_markup=InlineKeyboardMarkup(keyboard))

if __name__ == "__main__":
    Thread(target=run_flask, daemon=True).start()
    token = os.environ.get("BOT_TOKEN")
    app_bot = ApplicationBuilder().token(token).build()
    app_bot.add_handler(CommandHandler("start", start))
    print("Bot Started")
    app_bot.run_polling()
