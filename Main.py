import telebot

TOKEN = 'https://core.telegram.org/bots/api'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привіт! Бот працює.")

bot.polling()
