import asyncio
from aiogram import Dispatcher, Bot
from Handlers.Handlers import router

dp = Dispatcher()
bot = Bot(token="7076388063:AAFbcBndtPnfr0wh33UWtRTk5IuQY2LrMG4")

async def main():
    dp.include_router(router)
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('бот остановлен')