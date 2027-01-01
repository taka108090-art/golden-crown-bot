import os
import asyncio
import threading
from flask import Flask
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

app_flask = Flask(__name__)

@app_flask.route('/')
def home():
    return "Bot is Alive!"

def keep_alive():
    app_flask.run(host='0.0.0.0', port=8080)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot Chalche! 👑")

def main():
    asyncio.set_event_loop(asyncio.new_event_loop())
    threading.Thread(target=keep_alive, daemon=True).start()
    token = os.environ.get("BOT_TOKEN")
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
