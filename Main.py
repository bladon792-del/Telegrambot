import os
import threading
import telebot
from flask import Flask

TOKEN = 'https://core.telegram.org/bots/api'
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)


@app.route('/')
def index():
  return 'Бот працює'


@bot.message_handler(commands=['start'])
def send_welcome(message):
  bot.reply_to(message, 'Привіт! Бот працює.')


def run_bot():
  bot.polling(none_stop=True)


if __name__ == '__main__':
  bot_thread = threading.Thread(target=run_bot)
  bot_thread.start()
  port = int(os.environ.get('PORT', 8080))
  app.run(host='0.0.0.0', port=port)
