# Сначала установите библиотеку: pip install python-telegram-bot

import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Токен вашего бота от BotFather
TOKEN = "ВАШ_ТОКЕН_ЗДЕСЬ"

# Настройка логирования
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

# Основное меню клавиатуры
MAIN_KEYBOARD = [
    ["🧠 Умные карточки", "✍️ Практика"],
    ["🍅 Фокус (Таймер)", "📊 Моя статистика"]
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Приветственное сообщение и меню."""
    user = update.effective_user
    await update.message.reply_html(
        f"Привет, {user.mention_html()}! Я <b>StudyMaster Bot</b>.\n"
        "Твой персональный тренер для учебы.\n\n"
        "Выбери режим работы:",
        reply_markup=ReplyKeyboardMarkup(MAIN_KEYBOARD, resize_keyboard=True),
    )

# --- МОДУЛЬ 1: УМНЫЕ КАРТОЧКИ ---
async def cards_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📚 <b>Модуль «Умные карточки»</b>\n\n"
        "Выберите действие:\n"
        "1. Создать карточку (Текст, Формула, Дата)\n"
        "2. Режим повторения (Spaced Repetition)\n"
        "3. Импорт/Экспорт наборов",
        parse_mode='HTML'
    )

# --- МОДУЛЬ 2: ПРАКТИКА ---
async def practice_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✍️ <b>Модуль «Практика»</b>\n\n"
        "Какой режим запустим?\n"
        "🔹 Бесконечный тренажер\n"
        "⚡ Экспресс-тест (10 вопросов)\n"
        "🤯 Сложный уровень",
        parse_mode='HTML'
    )

# --- МОДУЛЬ 3: ФОКУС ---
async def focus_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🍅 <b>Модуль «Фокус»</b>\n\n"
        "Таймеры продуктивности:\n"
        "• Помодоро (25/5 мин)\n"
        "• Глубокая работа (50/10 мин)\n"
        "• Свой интервал",
        parse_mode='HTML'
    )

# Обработчик текстовых сообщений меню
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text == "🧠 Умные карточки":
        await cards_menu(update, context)
    elif text == "✍️ Практика":
        await practice_menu(update, context)
    elif text == "🍅 Фокус (Таймер)":
        await focus_menu(update, context)
    elif text == "📊 Моя статистика":
        await update.message.reply_text("Здесь будет ваша статистика успеваемости.")
    else:
        await update.message.reply_text("Пожалуйста, используйте кнопки меню.")

def main():
    """Запуск бота."""
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    application.run_polling()

if __name__ == "__main__":
    main()