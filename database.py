import aiosqlite

async def init_db():
    async with aiosqlite.connect("expenses.db") as db:
        # Таблица расходов: id, user_id, amount, category, date
        await db.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                amount REAL,
                category TEXT,
                date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()

async def add_expense(user_id, amount, category):
    async with aiosqlite.connect("expenses.db") as db:
        await db.execute(
            "INSERT INTO expenses (user_id, amount, category) VALUES (?, ?, ?)",
            (user_id, amount, category)
        )
        await db.commit()

async def get_user_expenses(user_id):
    async with aiosqlite.connect("expenses.db") as db:
        async with db.execute(
            "SELECT amount, category, date FROM expenses WHERE user_id = ? ORDER BY date DESC",
            (user_id,)
        ) as cursor:
            return await cursor.fetchall()
