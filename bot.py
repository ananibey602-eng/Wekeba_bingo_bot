import os
import telebot

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.reply_to(message, "ሰላም! ቦቱ በRender ላይ በተሳካ ሁኔታ እየሰራ ነው።")

bot.infinity_polling()
