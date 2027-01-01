import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📢 SUBSCRIBE CHANNEL", url="https://t.me/GOLDEN_CROWN_PROMOTE_BOT")],
        [InlineKeyboardButton("✅ I SUBSCRIBED", callback_data="check")],
        [InlineKeyboardButton("⭐ BUY PREMIUM", callback_data="premium")],
    ]
    await update.message.reply_text("👑 GOLDEN CROWN PROMOTE BOT\n\nFIRST JOIN CHANNEL, THEN TAP I SUBSCRIBED.", reply_markup=InlineKeyboardMarkup(keyboard))

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    if q.data == "check":
        await q.edit_message_text("✅ CHECKING... IF YOU JOINED, YOU ARE DONE 👑")
    elif q.data == "premium":
        await q.edit_message_text("⭐ PREMIUM\n🚀 1 MONTH - 100 STARS\n💎 LIFETIME - 500 STARS")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
app.run_polling()
