import telebot

TOKEN = "8450910824:AAEcSfZPb1OqEVJrn4koWcuD8q79rLzzXw8"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "سلام 👋 من ربات GoldGh هستم!")

@bot.message_handler(func=lambda m: True)
def echo_all(message):
    bot.reply_to(message, message.text)

print("ربات روشنه ✅")
bot.infinity_polling()