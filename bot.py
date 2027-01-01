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
DEFAULT_BAD_WORDS = ["fuck","fucking","fucker","sex","sexy","porn","xxx","bitch","bastard","dick","pussy","madarchod","madar chod","bhenchod","behenchod","chutiya","chut","chud","choda","chudi","bokachoda","kutta","kuttar baccha","harami","haramjada","mc","bc","randi","gandu","kankir pola","kankir chele","khankir","bal","chod","magi","magir pola","shala","shalar","abal","chodon","lund","gand"]

def get_filter(cid):
    if cid not in filters_on:
        filters_on[cid] = DEFAULT_FILTERS.copy()
    return filters_on[cid]
def get_words(cid):
    if cid not in bad_words:
        bad_words[cid] = set(DEFAULT_BAD_WORDS)
    return bad_words[cid]

async def start(update, context):
    user = update.effective_user
    keyboard = [[InlineKeyboardButton("SUBSCRIBE TELEGRAM", url=CHANNEL_LINK)], [InlineKeyboardButton("I SUBSCRIBE", callback_data="check_join")]]
    txt = "HELLO " + user.full_name.upper() + " 👑🦋\nYOU MUST JOIN OUR TELEGRAM CHANNEL TO WRITE IN THE GROUP."
    await update.message.reply_text(txt, reply_markup=InlineKeyboardMarkup(keyboard))

async def check_join(update, context):
    query = update.callback_query
    await query.answer()
    try:
        member = await context.bot.get_chat_member(CHANNEL, query.from_user.id)
        if member.status in ["member", "administrator", "creator"]:
            g_link = "https://t.me/" + BOT_USERNAME + "?startgroup=true"
            c_link = "https://t.me/" + BOT_USERNAME + "?startchannel=true"
            keyboard = [[InlineKeyboardButton("ADD ME TO YOUR GROUP", url=g_link)], [InlineKeyboardButton("ADD ME TO YOUR CHANNEL", url=c_link)]]
            txt2 = "Hey there! My name is Golden Crown - I'm here to help you manage your groups! Use /help to find out how to use me."
            await query.edit_message_text(txt2, reply_markup=InlineKeyboardMarkup(keyboard))
        else:
            await query.answer("YOU HAVE NOT JOINED YET! JOIN FIRST", show_alert=True)
    except:
        await query.answer("YOU HAVE NOT JOINED YET! JOIN FIRST", show_alert=True)

async def help_cmd(update, context):
    txt = "👑 GOLDEN CROWN - ALL COMMANDS\n\n/setwelcome HELLO... \n/welcome on\n/welcome off\n/setgoodbye BYE...\n/goodbye on\n/goodbye off\n/cleanservice on\n/cleanservice off\n/filter\n/filter link on\n/addfilter word\n/filters\n/delfilter word\n/link\n/ban\n/mute\n/unmute\n/warn\n/pin"
    await update.message.reply_text(txt)

async def setwelcome(update, context):
    if not context.args:
        await update.message.reply_text("Likho: /setwelcome HELLO")
        return
    welcome_msg[update.effective_chat.id] = " ".join(context.args)
    await update.message.reply_text("✅ Welcome set hoise!")
async def welcome_toggle(update, context):
    cid = update.effective_chat.id
    if context.args and context.args[0].lower() == "on":
        welcome_on.add(cid)
        await update.message.reply_text("✅ Welcome ON")
    else:
        welcome_on.discard(cid)
        await update.message.reply_text("❌ Welcome OFF")
async def setgoodbye(update, context):
    if not context.args:
        await update.message.reply_text("Likho: /setgoodbye BYE")
        return
    goodbye_msg[update.effective_chat.id] = " ".join(context.args)
    await update.message.reply_text("✅ Goodbye set hoise!")
async def goodbye_toggle(update, context):
    cid = update.effective_chat.id
    if context.args and context.args[0].lower() == "on":
        goodbye_on.add(cid)
        await update.message.reply_text("✅ Goodbye ON")
    else:
        goodbye_on.discard(cid)
        await update.message.reply_text("❌ Goodbye OFF")
async def clean_toggle(update, context):
    cid = update.effective_chat.id
    if context.args and context.args[0].lower() == "on":
        clean_on.add(cid)
        await update.message.reply_text("✅ Clean ON")
    else:
        clean_on.discard(cid)
        await update.message.reply_text("❌ Clean OFF")

async def filter_cmd(update, context):
    cid = update.effective_chat.id
    f = get_filter(cid)
    if not context.args:
        txt = "👑 FILTER SETTINGS:\n"
        for k, v in f.items():
            txt = txt + k + " - " + ("ON" if v else "OFF") + "\n"
        txt = txt + "\nChalu: /filter link on\nBondho: /filter link off"
        await update.message.reply_text(txt)
        return
    name = context.args[0].lower()
    val = context.args[1].lower() if len(context.args) > 1 else "on"
    if name in f:
        f[name] = (val == "on")
        await update.message.reply_text("✅ Filter " + name + " " + val.upper())
    else:
        await update.message.reply_text("Nai! link, badword, photo, video, sticker, forward, spam")
async def addfilter(update, context):
    if not context.args:
        await update.message.reply_text("Likho: /addfilter gali")
        return
    get_words(update.effective_chat.id).add(" ".join(context.args).lower())
    await update.message.reply_text("✅ Filter e add hoise!")
async def delfilter(update, context):
    if not context.args:
        await update.message.reply_text("Likho: /delfilter gali")
        return
    get_words(update.effective_chat.id).discard(" ".join(context.args).lower())
    await update.message.reply_text("✅ Filter theke delete hoise!")
async def listfilter(update, context):
    w = get_words(update.effective_chat.id)
    await update.message.reply_text("🚫 Blocked Words:\n" + "\n".join(w))

async def link_cmd(update, context):
    try:
        link = await context.bot.export_chat_invite_link(update.effective_chat.id)
        await update.message.reply_text("📩 GROUP LINK:\n" + link)
    except:
        await update.message.reply_text("Bot re Admin dao!")
async def ban_cmd(update, context):
    if update.message.reply_to_message:
        await context.bot.ban_chat_member(update.effective_chat.id, update.message.reply_to_message.from_user.id)
        await update.message.reply_text("✅ Banned!")
async def mute_cmd(update, context):
    if update.message.reply_to_message:
        await context.bot.restrict_chat_member(update.effective_chat.id, update.message.reply_to_message.from_user.id, permissions=None)
        await update.message.reply_text("✅ Muted!")
async def unmute_cmd(update, context):
    if update.message.reply_to_message:
        await context.bot.restrict_chat_member(update.effective_chat.id, update.message.reply_to_message.from_user.id, permissions=ChatPermissions(can_send_messages=True, can_send_media_messages=True, can_send_other_messages=True, can_add_web_page_previews=True))
        await update.message.reply_text("✅ Unmuted!")
async def warn_cmd(update, context):
    if update.message.reply_to_message:
        await update.message.reply_text("⚠️ Warn! " + update.message.reply_to_message.from_user.full_name)
async def pin_cmd(update, context):
    if update.message.reply_to_message:
        await context.bot.pin_chat_message(update.effective_chat.id, update.message.reply_to_message.message_id)
        await update.message.reply_text("✅ Pinned!")

async def handle_service(update, context):
    msg = update.message
    cid = update.effective_chat.id
    if cid in clean_on and (msg.new_chat_members or msg.left_chat_member):
        try:
            await msg.delete()
        except:
            pass
    if msg.new_chat_members and cid in welcome_on:
        for u in msg.new_chat_members:
            t = welcome_msg.get(cid, "HELLO NAME 👑 WELCOME!")
            t = t.replace("{name}", u.full_name)
            await msg.reply_text(t)
    if msg.left_chat_member and cid in goodbye_on:
        t = goodbye_msg.get(cid, "BYE NAME LEFT")
        t = t.replace("{name}", msg.left_chat_member.full_name)
        await msg.reply_text(t)

async def check_all_filters(update, context):
    msg = update.message
    if not msg or msg.from_user.is_bot:
        return
    cid = update.effective_chat.id
    f = get_filter(cid)
    text = (msg.text or msg.caption or "").lower()
    reason = None
    if f["badword"]:
        for w in get_words(cid):
            if w in text:
                reason = "Bad Word: " + w
                break
    if not reason and f["link"] and ("http" in text or "t.me" in text or "www." in text):
        reason = "Link nished!"
    if not reason and f["photo"] and msg.photo:
        reason = "Photo nished!"
    if not reason and f["video"] and msg.video:
        reason = "Video nished!"
    if not reason and f["sticker"] and msg.sticker:
        reason = "Sticker nished!"
    if not reason and f["forward"] and msg.forward_from:
        reason = "Forward nished!"
    if reason:
        try:
            await msg.delete()
        except:
            pass
        await context.bot.send_message(cid, "⚠️ Deleted! " + msg.from_user.full_name + " - " + reason)

def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    with socketserver.TCPServer(("", port), http.server.SimpleHTTPRequestHandler) as httpd:
        httpd.serve_forever()

def main():
        asyncio.set_event_loop(asyncio.new_event_loop())
        threading.Thread(
        target=keep_alive,
        daemon=True
    ).start()
        token = os.environ.get("BOT_TOKEN")
    app = Application.builder().token(token).build()
    app.add_handler(
        CommandHandler("start", start)
    )
    app.add_handler(
        CommandHandler("help", help_cmd)
    )
    app.add_handler(
        CommandHandler("setwelcome", setwelcome)
    )
    app.add_handler(
        CommandHandler("welcome", welcome_toggle)
    )
    app.add_handler(
        CommandHandler("setgoodbye", setgoodbye)
    )
    app.add_handler(
        CommandHandler("goodbye", goodbye_toggle)
    )
    app.add_handler(
        CommandHandler("cleanservice", clean_toggle)
    )
    app.add_handler(
        CommandHandler("filter", filter_cmd)
    )
    app.add_handler(
        CommandHandler("addfilter", addfilter)
    )
    app.add_handler(
        CommandHandler("filters", listfilter)
    )
    app.add_handler(
        CommandHandler("delfilter", delfilter)
    )
    app.add_handler(
        CommandHandler("link", link_cmd)
    )
    app.add_handler(
        CommandHandler("ban", ban_cmd)
    )
    app.add_handler(
        CommandHandler("mute", mute_cmd)
    )
    app.add_handler(
        CommandHandler("unmute", unmute_cmd)
    )
    app.add_handler(
        CommandHandler("warn", warn_cmd)
    )
    app.add_handler(
        CommandHandler("pin", pin_cmd)
    )
    app.add_handler(
        CallbackQueryHandler(
            check_join,
            pattern="check_join"
        )
    )
    app.add_handler(
        MessageHandler(
            filters.StatusUpdate.ALL,
            handle_service
        )
    )
    app.add_handler(
        MessageHandler(
            filters.ALL & ~filters.COMMAND,
            check_all_filters
        )
    )
    app.run_polling()
if __name__ == "__main__":    
    main()
