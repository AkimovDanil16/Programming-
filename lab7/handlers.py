
from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()


@router.message(Command("start"))
async def start_handler(message: Message):
    await message.answer(
        "Привіт! Я Echo Bot.\n"
        "Я повторюю твої повідомлення."
    )


@router.message(Command("help"))
async def help_handler(message: Message):
    await message.answer(
        "Мої команди:\n"
        "/start - запустити бота\n"
        "/help - список команд\n"
        "/about - інформація про бота"
    )


@router.message(Command("about"))
async def about_handler(message: Message):
    await message.answer(
        "Я Telegram Echo Bot.\n"
        "Створений на Python з використанням aiogram."
    )


@router.message()
async def echo_handler(message: Message):
    if message.text:
        await message.answer(message.text)
    else:
        await message.answer(
            "Я можу повторювати тільки текстові повідомлення!"
        )
