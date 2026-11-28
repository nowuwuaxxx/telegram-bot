import telebot
from telebot import types

# ЗАМЕНИ НА СВОЙ НОВЫЙ ТОКЕН
BOT_TOKEN ="9047808816:AAEAAkc2o4xCvTtnRaL6N9XVpu_An_Ql1KA"
ADMIN_ID = 5344323314  # Замени на свой Telegram ID

bot = telebot.TeleBot(BOT_TOKEN)

# Команда /start
@bot.message_handler(commands=['start'])
def start(message):
    text = """Привет! 👋

Напиши мне суть своего вопроса или то, что хочешь обсудить. Я передам это владельцу бота, и он свяжется с тобой в личных сообщениях, если это необходимо."""
    bot.reply_to(message, text)

# Все остальные сообщения пересылаются админу
@bot.message_handler(content_types=['text'])
def handle_message(message):
    user_id = message.from_user.id
    username = message.from_user.username or "не указано"
    first_name = message.from_user.first_name or ""
    
    # Формируем сообщение для админа
    admin_text = f"""📨 Новое сообщение от пользователя:

👤 Имя: {first_name}
🆔 Username: @{username}
📍 User ID: {user_id}

💬 Сообщение:
{message.text}
"""
    
    # Отправляем админу
    bot.send_message(ADMIN_ID, admin_text)
    
    # Подтверждение пользователю
    bot.reply_to(message, "✅ Спасибо! Твоё сообщение отправлено. Ожидай ответа в личных сообщениях.")

# Запуск бота
print("Бот запущен...")
bot.infinity_polling()
