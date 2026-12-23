import os
import random
import json
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")
SAVED_FILE = "saved.json"

def generate_username(length):
    chars = "abcdefghijklmnopqrstuvwxyz0123456789._"
    username = random.choice("abcdefghijklmnopqrstuvwxyz")

    while len(username) < length:
        username += random.choice(chars)

    return username

def save_username(username):
    try:
        with open(SAVED_FILE, "r") as f:
            saved = json.load(f)
    except:
        saved = []

    if username not in saved:
        saved.append(username)

    with open(SAVED_FILE, "w") as f:
        json.dump(saved, f)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "هلا بك!\n"
        "/gen3 - توليد يوزرات ثلاثية\n"
        "/gen4 - توليد يوزرات رباعية\n"
        "/save USER - حفظ يوزر\n"
        "/list - عرض المحفوظات"
    )

async def gen3(update: Update, context: ContextTypes.DEFAULT_TYPE):
    names = list(set(generate_username(3) for _ in range(20)))
    await update.message.reply_text("\n".join(names))

async def gen4(update: Update, context: ContextTypes.DEFAULT_TYPE):
    names = list(set(generate_username(4) for _ in range(20)))
    await update.message.reply_text("\n".join(names))

async def save(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("اكتب /save وبعدها اليوزر")
        return

    username = context.args[0].replace("@", "")
    save_username(username)
    await update.message.reply_text("تم الحفظ: @" + username)

async def show_list(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        with open(SAVED_FILE, "r") as f:
            saved = json.load(f)
    except:
        saved = []

    if not saved:
        await update.message.reply_text("ما عندك يوزرات محفوظة")
    else:
        await update.message.reply_text("\n".join("@" + x for x in saved))

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("gen3", gen3))
    app.add_handler(CommandHandler("gen4", gen4))
    app.add_handler(CommandHandler("save", save))
    app.add_handler(CommandHandler("list", show_list))

    app.run_polling()

if __name__ == "__main__":
    main()
