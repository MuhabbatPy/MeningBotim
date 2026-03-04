import asyncio
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command

# TOKEN degan joyga o'z tokeningizni qo'ying
TOKEN ="8589047047:AAGAWPIQpUm7lM6qjut87OrKK5R4S00r9NE"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    await message.answer("Assalomu alaykum! Men ishlashga tayyorman! 🚀")

@dp.message(F.photo)
async def photo_msg(message: types.Message):
    await message.answer("Vau, bu rasm menga yoqdi! ✨")

async def main():
    print("SEHRLI BOT ISHLADI! 🚀")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())