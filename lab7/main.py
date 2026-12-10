
import asyncio
import os

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

from handlers import router


async def main():
    load_dotenv()

    token = os.getenv("BOT_TOKEN")

    if not token:
        raise ValueError("Токен не знайдено!")

    bot = Bot(token=token)
    dp = Dispatcher()

    dp.include_router(router)

    print("Бот успішно запущений!")

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
