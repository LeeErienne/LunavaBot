from telebot import TeleBot
from dotenv import load_dotenv
import os

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
BOT_TOKEN=8567613458:AAFUmZS6IHSVUvaBtGjyYW1E5xZK4OEKCQw

bot = TeleBot(BOT_TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "سلام 🌸 به آموزشگاه زبان ما خوش اومدی!\nبرای شروع /register رو بزن 💬")

@bot.message_handler(commands=["register"])
def register(message):
    bot.reply_to(message, "ثبت‌نام به‌زودی فعال می‌شود 🛠️")

print("Bot is Working...")
bot.infinity_polling()
