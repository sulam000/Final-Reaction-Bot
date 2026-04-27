import telebot
import time
from flask import Flask
from threading import Thread

# بەشی هێشتنەوەی سێرڤەرەکە بە بەخەبەری
app = Flask('')
@app.route('/')
def home():
    return "Bot is Running!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# --- لێرە تۆکنەکەت دابنێ ---
API_TOKEN = '8654078609:AAH-Yu9nygnOYGP0_LoqR2rXQvnwUeUsiSA'
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(func=lambda message: True)
def reaction_bot(message):
    emojis = ['👍', '❤️', '🔥', '🥰', '👏']
    for e in emojis:
        try:
            bot.set_message_reaction(message.chat.id, message.message_id, [telebot.types.ReactionTypeEmoji(e)], is_big=False)
            time.sleep(0.1)
        except:
            continue

if __name__ == "__main__":
    keep_alive() 
    bot.polling(none_stop=True)
