import asyncio
from database import init_db

async def test():
    try:
        await init_db()
        print("База данных успешно инициализирована (expenses.db создана).")
    except Exception as e:
        print(f"Ошибка при создании базы: {e}")

if __name__ == "__main__":
    asyncio.run(test())
