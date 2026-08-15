import asyncio
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from bot.config import settings
from bot.database.db import init_db
from bot.handlers.user import router as user_router
from bot.handlers.admin import router as admin_router

async def main():
    load_dotenv()
    if not settings.bot_token:
        raise RuntimeError("BOT_TOKEN is missing")
    await init_db()
    dp = Dispatcher()
    dp.include_router(user_router)
    dp.include_router(admin_router)
    await dp.start_polling(Bot(settings.bot_token))

if __name__ == "__main__":
    asyncio.run(main())
