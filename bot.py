import os, asyncio, threading, http.server, socketserver
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ChatPermissions
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, ContextTypes, filters

CHANNEL = "@TECHEARNGROW"
CHANNEL_LINK = "https://t.me/TECHEARNGROW"
BOT_USERNAME = "GOLDEN_CROWN_PROMOTE_BOT"

welcome_msg = {}
goodbye_msg = {}
welcome_on = set()
goodbye_on = set()
clean_on = set()
filters_on = {}
bad_words = {}

DEFAULT_FILTERS = {"link": True, "badword": True, "photo": False, "video": False, "sticker": False, "forward": False, "spam": True}
DEFAULT_BAD_WORDS = [
    "fuck", "fucking", "fucker", "sex", "sexy", "porn", "xxx", "bitch", "bastard", "dick", "pussy",
    "madarchod", "madar chod", "bhenchod", "behenchod", "chutiya", "chut", "chud", "choda", "chudi",
    "bokachoda", "kutta", "kuttar baccha", "harami", "haramjada", "mc", "bc", "randi", "gandu",
    "kankir pola", "kankir chele", "khankir", "bal", "chod", "magi", "magir pola",
    "shala", "shalar", "abal", "chodon", "lund", "gand", "gandu"
]

def get_filter(cid):
    if cid not in filters_on: filters_on[cid] = DEFAULT_FILTERS.copy()
    return filters_on[cid]
def get_words(cid):
    if cid not in bad_words: bad_words[cid] = set(DEFAULT_BAD_WORDS)
    return bad_words[cid]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    keyboard = [
        [InlineKeyboardButton("SUBSCRIBE TELEGRAM", url=CHANNEL_LINK)],
        [InlineKeyboardButton("I SUBSCRIBE", callback_data="check_join")]
    ]
    await update.message.reply_text(
        f"HELLO {user.full_name.upper()} 👑🦋\nYOU MUST JOIN OUR TELEGRAM CHANNEL TO WRITE IN THE GROUP.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def check_join(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    try:
        member = await context.bot.get_chat_member(CHANNEL, query.from_user.id)
        if member.status in ["member", "administrator", "creator"]:
            keyboard = [
                [InlineKeyboardButton("ADD ME TO YOUR GROUP", url=f"https://t.me/{BOT_USERNAME}?startgroup=true")],
                [InlineKeyboardButton("ADD ME TO YOUR CHANNEL", url=f"https://t.me/{BOT_USERNAME}?startchannel=true")]
            ]
            await query.edit_message_text(
                "Hey there! My name is Golden Crown - I'm here to help you manage your groups! Use /help to find out how to use me to my full potential.\n\nJoin my news channel to get information on all the latest updates.",
                reply_markup=InlineKeyboardMarkup(keyboard)
            )
        else:
            await query.answer("YOU HAVE NOT JOINED YET! JOIN FIRST", show_alert=True)
    except:
        await query.answer("YOU HAVE NOT JOINED YET! JOIN FIRST", show_alert=True)

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👑 GOLDEN CROWN - ALL COMMANDS\n\n"
        "/setwelcome HELLO... - Welcome সেট করো\n/welcome on - Welcome চালু\n/welcome off - Welcome বন্ধ\n"
        "/setgoodbye BYE... - Leave মেসেজ সেট করো\n/goodbye on - Goodbye চালু\n/goodbye off - Goodbye বন্ধ\n"
        "/cleanservice on - Joined/Left মেসেজ ডিলিট\n/cleanservice off - Clean বন্ধ\n"
        "/filter - ফিল্টার সেটিংস দেখো\n/filter link on - লিংক ফিল্টার চালু\n/addfilter শব্দ - ফিল্টারে শব্দ এড\n/filters - ফিল্টার লিস্ট\n/delfilter শব্দ - ফিল্টার ডিলিট\n"
        "/link - গ্রুপ লিংক পাও\n/ban - Reply দিয়ে Ban\n/mute - Reply দিয়ে Mute\n/unmute - Reply দিয়ে Unmute\n/warn - Reply দিয়ে Warn\n/pin - Reply দিয়ে Pin"
    )

async def setwelcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args: return await update.message.reply_text("লিখো: /setwelcome HELLO {name} WELCOME!")
    welcome_msg[update.effective_chat.id] = " ".join(context.args)
    await update.message.reply_text("✅ Welcome সেট হইছে!")
async def welcome_toggle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cid = update.effective_chat.id
    if context.args and context.args[0].lower() == "on":
        welcome_on.add(cid); await update.message.reply_text("✅ Welcome ON")
    else:
        welcome_on.discard(cid); await update.message.reply_text("❌ Welcome OFF")
async def setgoodbye(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args: return await update.message.reply_text("লিখো: /setgoodbye BYE {name}")
    goodbye_msg[update.effective_chat.id] = " ".join(context.args)
    await update.message.reply_text("✅ Goodbye সেট হইছে!")
async def goodbye_toggle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cid = update.effective_chat.id
    if context.args and context.args[0].lower() == "on":
        goodbye_on.add(cid); await update.message.reply_text("✅ Goodbye ON")
    else:
        goodbye_on.discard(cid); await update.message.reply_text("❌ Goodbye OFF")
async def clean_toggle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cid = update.effective_chat.id
    if context.args and context.args[0].lower() == "on":
        clean_on.add(cid); await update.message.reply_text("✅ Clean Service ON")
    else:
        clean_on.discard(cid); await update.message.reply_text("❌ Clean Service OFF")

async def filter_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cid = update.effective_chat.id
    f = get_filter(cid)
    if not context.args:
        txt = "👑 FILTER SETTINGS:\n\n"
        for k, v in f.items(): txt += f"{'✅' if v else '❌'} {k} - {'ON' if v
