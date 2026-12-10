import asyncio
import os

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

from bot import router


async def main():
    load_dotenv()

    token = os.getenv("BOT_TOKEN")

    if not token:
        raise ValueError("Токен бота не знайдено!")

    bot = Bot(token=token)
    dp = Dispatcher()

    dp.include_router(router)

    print("Бот запущений!")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())