from aiogram import Bot, Dispatcher, executor, types
import openai, os

BOT_TOKEN = os.getenv("8546119233:AAE7HIOFBgjQRbfHuZu7DxSR_3fvLIA_jfM")
openai.api_key = os.getenv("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")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=["start"])
async def start_handler(message: types.Message):
    await message.answer("Assalomu alaykum 😊 Matn yozing:")

@dp.message_handler()
async def image_handler(message: types.Message):
    await message.answer("🎨 Rasm tayyorlanmoqda...")
    try:
        response = openai.Image.create(prompt=message.text, size="1024x1024")
        await message.answer_photo(response["data"][0]["url"])
    except:
        await message.answer("❌ Xatolik. Keyinroq urinib ko‘ring.")

if __name__ == "__main__":
    executor.start_polling(dp)
