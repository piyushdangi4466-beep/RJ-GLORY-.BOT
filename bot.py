import os
import sqlite3
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))
if not TOKEN:
    raise RuntimeError("Set BOT_TOKEN in your hosting environment.")

bot = telebot.TeleBot(TOKEN)
DB = "files.db"

def connect():
    con = sqlite3.connect(DB)
    con.execute("""CREATE TABLE IF NOT EXISTS files (
        code TEXT PRIMARY KEY, file_id TEXT NOT NULL,
        file_name TEXT NOT NULL, file_type TEXT NOT NULL
    )""")
    return con

def admin(user_id):
    return ADMIN_ID != 0 and user_id == ADMIN_ID

@bot.message_handler(commands=["start"])
def start(message):
    args = message.text.split(maxsplit=1)
    if len(args) > 1 and args[1].startswith("file_"):
        code = args[1][5:]
        con = connect()
        row = con.execute(
            "SELECT file_id,file_name,file_type FROM files WHERE code=?", (code,)
        ).fetchone()
        con.close()
        if not row:
            bot.reply_to(message, "File nahi mili. Link check karein.")
            return
        fid, name, kind = row
        caption = f"🔥 RJ GLORY\n📁 {name}"
        if kind == "photo":
            bot.send_photo(message.chat.id, fid, caption=caption)
        elif kind == "video":
            bot.send_video(message.chat.id, fid, caption=caption)
        else:
            bot.send_document(message.chat.id, fid, caption=caption)
        return
    bot.reply_to(message, "🔥 Welcome to RJ GLORY!\n/files - Guild Glory files\n/myid - Your Telegram ID")

@bot.message_handler(commands=["myid"])
def myid(message):
    bot.reply_to(message, f"Your Telegram ID: {message.from_user.id}")

@bot.message_handler(commands=["files"])
def files(message):
    con = connect()
    rows = con.execute("SELECT code,file_name FROM files ORDER BY rowid DESC").fetchall()
    con.close()
    if not rows:
        bot.reply_to(message, "Abhi koi file upload nahi hui.")
        return
    markup = InlineKeyboardMarkup()
    username = bot.get_me().username
    for code, name in rows:
        markup.add(InlineKeyboardButton(
            f"📥 {name[:45]}",
            url=f"https://t.me/{username}?start=file_{code}"
        ))
    bot.reply_to(message, "🔥 RJ GLORY Guild Glory Files", reply_markup=markup)

@bot.message_handler(content_types=["document", "video", "photo"])
def upload(message):
    if not admin(message.from_user.id):
        bot.reply_to(message, "Sirf admin upload kar sakta hai.")
        return
    if message.document:
        fid, name, kind = message.document.file_id, message.document.file_name or "file", "document"
    elif message.video:
        fid, name, kind = message.video.file_id, message.video.file_name or "video", "video"
    else:
        fid, name, kind = message.photo[-1].file_id, "photo", "photo"
    code = f"{message.message_id}{message.from_user.id}"
    con = connect()
    con.execute("INSERT OR REPLACE INTO files VALUES (?,?,?,?)", (code, fid, name, kind))
    con.commit()
    con.close()
    bot.reply_to(message, f"✅ Saved!\nShare link:\nhttps://t.me/{bot.get_me().username}?start=file_{code}")

print("RJ GLORY Bot running")
bot.infinity_polling(skip_pending=True)
