import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from database import init_db, add_expense, get_user_expenses

# Вставь сюда свой токен, который получил от BotFather
TOKEN = "8736160205:AAFweS-apDkDKurjF976tyaYY2isfiiafm8"

dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет! Я помогу вести учет расходов.\n\n"
        "Пиши: `Число Категория` (например: 500 Еда)\n"
        "История: /history"
    )

@dp.message(Command("history"))
async def cmd_history(message: types.Message):
    expenses = await get_user_expenses(message.from_user.id)
    if not expenses:
        await message.answer("Записей нет.")
        return
    
    report = "Последние расходы:\n"
    for amount, category, date in expenses[:10]:
        report += f"🔹 {amount} — {category} ({date[:10]})\n"
    await message.answer(report)

@dp.message()
async def process_expense(message: types.Message):
    try:
        parts = message.text.split(maxsplit=1)
        if len(parts) < 2:
            return

        amount = float(parts[0].replace(',', '.'))
        category = parts[1]

        await add_expense(message.from_user.id, amount, category)
        await message.answer(f"✅ Записал: {amount} на {category}")
    except ValueError:
        pass

async def main():
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    bot = Bot(token=TOKEN)
    await init_db()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
