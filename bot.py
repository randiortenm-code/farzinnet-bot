
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "به FarzinNet خوش آمدید 🌐\n\n"
        "برای خرید اشتراک از /buy استفاده کنید.\n"
        "برای مشاهده اشتراک از /myaccount استفاده کنید.\n"
        "برای پشتیبانی از /support استفاده کنید."
    )

async def buy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("بخش خرید اشتراک به‌زودی فعال می‌شود.")

async def myaccount(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("هنوز اشتراکی برای شما ثبت نشده است.")

async def support(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("برای پشتیبانی پیام خود را ارسال کنید.")

def main():
    token = os.environ.get("BOT_TOKEN")

    if not token:
        raise ValueError("BOT_TOKEN is missing")

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("buy", buy))
    app.add_handler(CommandHandler("myaccount", myaccount))
    app.add_handler(CommandHandler("support", support))

    app.run_polling()

if __name__ == "__main__":
    main()
