import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command

BOT_TOKEN = "8271757960:AAHsqCzk6Pdp6VwSAMa9SEruFRYEVYgiz8Q"

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    @dp.message(Command("start"))
    async def start(message: Message):
        await message.answer("Бот працює ✅")

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
