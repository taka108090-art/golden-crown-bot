import os
import asyncio
import threading
import http.server
import socketserver
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

CHANNEL = "@TECHEARNGROW"
CHANNEL_LINK = "https://t.me/TECHEARNGROW"
BOT_USERNAME = "GOLDEN_CROWN_PROMOTE_BOT"
TOKEN = os.environ.get("BOT_TOKEN")

# Render Live রাখার জন্য
PORT = int(os.environ.get("PORT", 10000))
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"Bot Live")
    def log_message(self, *a): pass
threading.Thread(target=lambda: socketserver.TCPServer(("0.0.0.0", PORT), H).serve_forever(), daemon=True).start()

# STEP 1 - START
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.type != "private":
        return
    kb = [[InlineKeyboardButton("SUBSCRIBE TELEGRAM", url=CHANNEL_LINK)],
          [InlineKeyboardButton("I SUBSCRIBE", callback_data="check_join")]]
    await update.message.reply_text(
        "HELLO! YOU MUST JOIN OUR TELEGRAM CHANNEL TO WRITE IN THE GROUP.",
        reply_markup=InlineKeyboardMarkup(kb))

# STEP 2 + 3 - I SUBSCRIBE এর পর ২টা অপশন
async def check_join(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    try:
        m = await context.bot.get_chat_member(CHANNEL, q.from_user.id)
        if m.status in ["member", "administrator", "creator"]:
            kb = [[InlineKeyboardButton("ADD ME TO YOUR GROUP", url=f"https://t.me/{BOT_USERNAME}?startgroup=true")],
                  [InlineKeyboardButton("ADD ME TO YOUR CHANNEL", url=f"https://t.me/{BOT_USERNAME}?startchannel=true")]]
            await q.edit_message_text(
                "WELCOME! YOU JOINED ✅\n\nNow Add Me:",
                reply_markup=InlineKeyboardMarkup(kb))
        else:
            await q.answer("YOU HAVE NOT JOINED YET! JOIN FIRST", show_alert=True)
    except:
        await q.answer("YOU HAVE NOT JOINED YET! JOIN FIRST", show_alert=True)

async def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(check_join, pattern="check_join"))
    print("Bot Started")
    await app.run_polling()

if __name__ == "__main__":
    asyncio.run(main())
