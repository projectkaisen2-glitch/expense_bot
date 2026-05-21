# Telegram Expense Tracker Bot

A simple and efficient Telegram bot for tracking daily expenses, built with Python, `aiogram 3.x`, and `aiosqlite`.

## Features
- **Add Expenses:** Easily log expenses by sending a message in the format: `Amount Category` (e.g., `500 Food`).
- **History Logs:** View your last 10 transactions using the `/history` command.
- **Asynchronous Database:** Uses `sqlite3` via `aiosqlite` to ensure fast and non-blocking data storage.

## Tech Stack
- **Language:** Python 3.12+
- **Framework:** aiogram 3.x (Asynchronous Telegram Bot API)
- **Database:** SQLite (via aiosqlite)

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/expense_bot.git](https://github.com/YOUR_USERNAME/expense_bot.git)
   cd expense_bot
