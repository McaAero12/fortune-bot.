import os
import random
from dotenv import load_dotenv
import telebot

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

PREDICTIONS = [
    "Звезды говорят — определенно ДА! (Но это не точно)",
    "Хм, скорее всего нет. Попробуй позже.",
    "Мои сенсоры подсказывают, что всё сложится удачно!",
    "Знаки туманны, но я бы не стал на это рассчитывать.",
    "Абсолютно точно! Космос на твоей стороне.",
    "Вероятность крайне мала, спроси меня завтра.",
    "Да, но тебе придется приложить усилия!"
]

@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        "Привет! Я вижу твое будущее. Задай мне любой вопрос, "
        "на который можно ответить 'Да' или 'Нет', а потом введи команду /predict."
    )
    bot.reply_to(message, welcome_text)


@bot.message_handler(commands=['predict'])
def send_prediction(message):
    # Выбираем случайное предсказание из списка
    random_prediction = random.choice(PREDICTIONS)
    bot.reply_to(message, random_prediction)


@bot.message_handler(content_types=['text'])
def handle_other_messages(message):
    stub_text = "Хм, это не похоже на вопрос. Напиши /predict, чтобы узнать судьбу!"
    bot.reply_to(message, stub_text)

if __name__ == '__main__':
    print("Бот успешно запущен и гадает...")
    bot.infinity_polling()

