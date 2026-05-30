from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import os

TOKEN = "8973344120:AAFUiKJGB1pTWr3JnmKrx8WBGazsvWAI55w"

# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to Account Hack Assistant Bot\n\n"
        
"📌 FAQ Preview:"

"1️⃣ What info do I need?"

"👉 The Instagram username is enough to begin the process."

"However, extra details like location, email and phone number connected to the account can help speed up the attack"

"2️⃣ Time needed? → 30–60 minutes"

"3️⃣ Price? → $250 per target"

"4️⃣ Payment? → Click button"

"5️⃣ Full account access? → Yes, full access"

"6️⃣ 2FA? → Disabled"

"7️⃣ Need to log in? → No. We deliver via MegaLink"

"8️⃣ Will the victim notice? → No trace at all"
"9️⃣ Proof? → Full video login proof"

"👇 Chopython-telegram-bot==20.7ose your option"

        "Use /help to see available commands."
    )

# /help
async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📌 Available Commands:\n\n"
        "/snapchat_hack - Hack Snapchat account\n"
        "/instagram_hack - Hack Instagram account\n"
        "/recover_hacked - Recover a hacked account\n"
        "/security_tips - How to secure your account\n"
        "/official_links - Official recovery and hack pages"
    )

# Snapchat hack
async def snapchat_hack(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👻 Snapchat Hack:\n\n"
        "t.me/Gregypiper"
    )

# Instagram hack
async def instagram_hack(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📸 Instagram Hack:\n\n"
        "t.me/Gregypiper"
    )

# Recover hacked
async def recover_hacked(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚨 Recover hacked accounts:\n\n"
        "t.me/Gregypiper"
    )

# Security tips
async def security_tips(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔐 Security Tips:\n\n"
        "• Use strong passwords\n"
        "• Enable 2FA\n"
        "• Never share login codes\n"
        "• Avoid suspicious links"
    )

# Official links
async def official_links(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌐 Official Links:\n\n"
        "t.me/Gregypiper"
    )

def main():
    app = (
    Application.builder()
    .token(TOKEN)
    .connect_timeout(30)
    .read_timeout(30)
    .write_timeout(30)
    .pool_timeout(30)
    .build()
)

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("snapchat_hack", snapchat_hack))
    app.add_handler(CommandHandler("instagram_hack", instagram_hack))
    app.add_handler(CommandHandler("recover_hacked", recover_hacked))
    app.add_handler(CommandHandler("security_tips", security_tips))
    app.add_handler(CommandHandler("official_links", official_links))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
