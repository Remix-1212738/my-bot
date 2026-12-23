import os
import random
import json
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")
PORT = int(os.getenv("PORT", 10000))

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is running!")

def run_server():
    HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()

def generate_username(length):
    chars = "abcdefghijklmnopqrstuvwxyz0123456789._"
    return random.choice("abcdefghijklmnopqrstuvwxyz") + "".join(
        random.choice(chars) for _ in range(length - 1)
    )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "اهلا بك!\n"
        "/gen3 - يوزرات ثلاثية\n"
        "/gen4 - يوزرات رباعية\n"
        "/save USER - حفظ يوزر\n"
        "/list - عرض المحفوظات"
    )

async def generate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    length = int(context.args[0])
    names = set(generate_username(length) for _ in range(20))
    await update.message.reply_text("\n".join("@" + n for n in names))

async def save(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("اكتب /save وبعدها اليوزر")
        return

    username = context.args[0].replace("@", "")
    try:
        with open("saved.json", "r") as f:
            saved = json.load(f)
    except:
        saved = []

    if username not in saved:
        saved.append(username)

    with open("saved.json", "w") as f:
        json.dump(saved, f)

    await update.message.reply_text("تم الحفظ @" + username)

async def show_list(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        with open("saved.json", "r") as f:
            saved = json.load(f)
    except:
        saved = []

    await update.message.reply_text(
        "\n".join("@" + n for n in saved) if saved else "القائمة فارغة"
    )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is missing")

    threading.Thread(target=run_server, daemon=True).start()

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("gen3", lambda u, c: generate(u, c)))
    app.add_handler(CommandHandler("gen4", lambda u, c: generate(u, c)))
    app.add_handler(CommandHandler("save", save))
    app.add_handler(CommandHandler("list", show_list))

    app.run_polling()

if __name__ == "__main__":
    main()
