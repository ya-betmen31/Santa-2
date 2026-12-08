import os
import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Включаем логирование, чтобы видеть ошибки
logging.basicConfig(level=logging.INFO)

# Получаем токен из переменной окружения (FadeHost сам подставит его)
TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Команда /start — приветствие
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        f"Привет, {message.from_user.first_name}! 🎄\n"
        "Я бот для Тайного Санты. Используй:\n"
        "/join — присоединиться к игре\n"
        "/list — посмотреть список участников"
    )

# Команда /join — участник записывается (пока просто подтверждение)
@dp.message(Command("join"))
async def cmd_join(message: types.Message):
    await message.answer("✅ Ты присоединился к Тайному Санте! 🎉 Ждём остальных.")

# Команда /list — список участников (сейчас пустой, чтобы работало сразу)
@dp.message(Command("list"))
async def cmd_list(message: types.Message):
    await message.answer("📋 Список участников пока пуст. Добавь себя через /join.")

# Запуск бота
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
