import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Кнопка "Повторить"
repeat_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="🔁 Повторить", callback_data="repeat")]
    ]
)

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer(
        "Отправьте @username который хотите проверить в базе"
    )

@dp.message()
async def check_handler(message: types.Message):
    loading = await message.answer("⏳ Проверяем запрос...")
    await asyncio.sleep(2)

    await loading.delete()

    await message.answer(
        "❌ Ваш запрос не найден в базе.",
        reply_markup=repeat_keyboard
    )

@dp.callback_query(lambda c: c.data == "repeat")
async def repeat_handler(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.answer(
        "Отправьте @username который хотите проверить в базе"
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
