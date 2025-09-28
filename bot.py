import os
from aiogram import Bot, Dispatcher, types, executor
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("❌ توکن ربات در فایل .env پیدا نشد!")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

main_kb = InlineKeyboardMarkup(row_width=1)
main_kb.add(
    InlineKeyboardButton("📡 فعال‌سازی هشدار", callback_data="enable_alerts"),
    InlineKeyboardButton("⚙️ تنظیمات", callback_data="settings")
)

@dp.message_handler(commands=["start"])
async def cmd_start(message: types.Message):
    await message.answer(
        "سلام 👋\nبه ربات نمونهٔ نهنگ‌یاب خوش اومدی!\nاز منو یکی از گزینه‌ها رو انتخاب کن:",
        reply_markup=main_kb
    )

@dp.callback_query_handler(lambda c: c.data == "enable_alerts")
async def enable_alerts(callback_query: types.CallbackQuery):
    await bot.answer_callback_query(callback_query.id)
    await bot.send_message(callback_query.from_user.id, "✅ هشدارها فعال شدند (نسخهٔ نمایشی).")

@dp.callback_query_handler(lambda c: c.data == "settings")
async def settings(callback_query: types.CallbackQuery):
    await bot.answer_callback_query(callback_query.id)
    await bot.send_message(callback_query.from_user.id, "⚙️ تنظیمات در حال توسعه است...")

if __name__ == "__main__":
    print("🚀 Bot is running...")
    executor.start_polling(dp, skip_updates=True)