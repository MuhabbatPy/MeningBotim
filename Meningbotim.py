import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton # Tugmalar uchun kerakli narsalar

TOKEN ="8589047047:AAGAWPIQpUm7lM6qjut87OrKK5R4S00r9NE"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_command(message: types.Message):
    # 1. Tugmalarni yasaymiz
    tugma1 = KeyboardButton(text="Mening profilim 👤")
    tugma2 = KeyboardButton(text="Yordam 🆘")
    
    # 2. Tugmalarni qatorga tizib chiqamiz
    menyu = ReplyKeyboardMarkup(
        keyboard=[
            [tugma1, tugma2] # Ikkalasini bitta qatorga qo'ydik
        ],
        resize_keyboard=True # Tugmalar katta bo'lib ketmasligi uchun
    )
    
    await message.answer("Assalomu alaykum! Pastdagi tugmalardan birini tanlang:", reply_markup=menyu)

# Tugma bosilganda nima bo'lishini yozamiz
@dp.message(F.text == "Mening profilim 👤")
async def profile_info(message: types.Message):
    await message.answer(f"Sizning ismingiz: {message.from_user.first_name}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())