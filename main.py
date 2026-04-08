import asyncio
from os import getenv
from dotenv import load_dotenv

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

#1.
# TOKEN = "8301046770:AAGZGLPM96i8lD1__0T8Rqg7h9yfAa7xXXo"

load_dotenv()
TOKEN = getenv("TOKEN")
dp = Dispatcher()


# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer("Assalom alaykum! Botimizga Xush kelibsiz!")


# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
