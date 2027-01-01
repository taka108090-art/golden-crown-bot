import os
import asyncio
import threading
import http.server
import socketserver
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

CHANNEL = "@TECHEARNGROW"
CHANNEL_LINK = "https://t.me/TECHEARNGROW"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    full_name = user.full_name.upper()
    keyboard = [
        [InlineKeyboardButton("SUBSCRIBE TELEGRAM", url=CHANNEL_LINK)],
        [InlineKeyboardButton("I SUBSCRIBE", callback_data="check_join")]
    ]
    await update.message.reply_text(
        f"HELLO {full_name} 👑🦋\nYOU MUST JOIN OUR TELEGRAM CHANNEL TO WRITE IN THE GROUP.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def check_join(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    try:
        member = await context.bot.get_chat_member(CHANNEL, user_id)
        if member.status in ["member", "administrator", "creator"]:
            await query.edit_message_text(
                "JOIN DONE! THANK YOU!\n\n"
                "GOLDEN CROWN BOT INFO:\n"
                "BOT NAME: Golden Crown Bot\n"
                "CHANNEL: https://t.me/TECHEARNGROW\n"
                "OWNER: @sayed_al_bin_sojib_00\n"
                "STATUS: Active / Live"
            )
        else:
            await query.answer("YOU HAVE NOT JOINED YET! JOIN FIRST", show_alert=True)
    except:
        await query.answer("YOU HAVE NOT JOINED YET! JOIN FIRST", show_alert=True)

def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", port), handler) as httpd:
        httpd.serve_forever()

def main():
    asyncio.set_event_loop(asyncio.new_event_loop())
    threading.Thread(target=keep_alive, daemon=True).start()
    token = os.environ.get("BOT_TOKEN")
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(check_join, pattern="check_join"))
    app.run_polling()

if __name__ == "__main__":
    main()
