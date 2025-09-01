import os
import telebot
from flask import Flask, request

TOKEN = os.getenv("8447036736:AAEwJn6wugjKPwO_pUax8HaQUDGj1c7iFxQ")
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

# 🔒 Sadece bu grup için
ALLOWED_GROUP_ID = -1001234567890   # Wilson grubunun chat_id'sini buraya yaz

# 🚫 Yasaklı kelimeler
BAD_WORDS = ["amk", "oç", "sik", "orospu", "aq", "piç", "ananı", "göt"]

# 🔗 Link engelleme
import re
LINK_PATTERN = re.compile(r"(https?://\S+|t\.me/\S+)")

# 🎨 Şekilli yazı
def stylish_text(text):
    return f"〘 ✨ {text.upper()} ✨ 〙"

# 👋 Yeni gelen kullanıcıya hoş geldin
@bot.message_handler(content_types=['new_chat_members'])
def welcome(message):
    if message.chat.id != ALLOWED_GROUP_ID:
        return

    for user in message.new_chat_members:
        username = f"@{user.username}" if user.username else "Yok"
        fullname = f"{user.first_name or ''} {user.last_name or ''}".strip()
        group_name = message.chat.title

        welcome_text = f"""
{stylish_text("Wilson Family Grubuna Hoşgeldin")} 🎉

👤 Kullanıcı: {fullname}
🔖 Kullanıcı Adı: {username}
🆔 ID: <code>{user.id}</code>
👥 Grup: {group_name}

⚠️ Buradaki davranışlardan biz sorumlu değiliz.
"""
        bot.send_message(message.chat.id, welcome_text, parse_mode="HTML")

# 🚫 Küfür ve Link engelleme
@bot.message_handler(func=lambda message: True)
def filter_messages(message):
    if message.chat.id != ALLOWED_GROUP_ID:
        return
    if not message.text:
        return

    text = message.text.lower()

    # Küfür kontrolü
    for word in BAD_WORDS:
        if word in text:
            try:
                bot.delete_message(message.chat.id, message.message_id)
                bot.send_message(message.chat.id, f"⚠️ {message.from_user.first_name}, küfür yasaktır!")
                return
            except:
                pass

    # Link kontrolü
    if LINK_PATTERN.search(text):
        try:
            bot.delete_message(message.chat.id, message.message_id)
            bot.send_message(message.chat.id, f"🔗 {message.from_user.first_name}, link yasaktır!")
        except:
            pass

# 🌐 Flask route (Render için)
@app.route("/" + TOKEN, methods=['POST'])
def getMessage():
    json_str = request.get_data().decode('UTF-8')
    update = telebot.types.Update.de_json(json_str)
    bot.process_new_updates([update])
    return "!", 200

@app.route("/", methods=['GET'])
def webhook():
    return "Wilson Guard Bot Çalışıyor 🔰", 200