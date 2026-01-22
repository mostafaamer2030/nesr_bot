import telebot
import sqlite3
from datetime import datetime

TOKEN = "8536146502:AAHjqaQXMWY5zNcdRyaYebInPgUsz1k1KgI"
bot = telebot.TeleBot(TOKEN)

conn = sqlite3.connect("data.db", check_same_thread=False)
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS data (id TEXT PRIMARY KEY, phone TEXT)")
cur.execute("CREATE TABLE IF NOT EXISTS subs (user_id TEXT PRIMARY KEY, expiry TEXT)")
conn.commit()

def is_subscribed(user_id):
    cur.execute("SELECT expiry FROM subs WHERE user_id=?", (user_id,))
    row = cur.fetchone()
    return row and datetime.now() <= datetime.fromisoformat(row[0])

def search_id(id_):
    cur.execute("SELECT phone FROM data WHERE id=?", (id_,))
    row = cur.fetchone()
    return row[0] if row else None

@bot.message_handler(commands=["start"])
def start(msg):
    bot.reply_to(msg, "👋 ابعت الـ ID")

@bot.message_handler(func=lambda m: True)
def handle(msg):
    uid = str(msg.from_user.id)

    if not is_subscribed(uid):
        bot.reply_to(msg, "🚫 الخدمة باشتراك شهري")
        return

    phone = search_id(msg.text.strip())
    if phone:
        bot.reply_to(msg, f"📞 الرقم:\n{phone}")
    else:
        bot.reply_to(msg, "❌ مش موجود")

bot.infinity_polling()
