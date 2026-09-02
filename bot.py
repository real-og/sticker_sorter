from aiogram import types
from aiogram import executor
from aiogram import Bot, Dispatcher
from aiogram.contrib.fsm_storage.memory import MemoryStorage
import logging
from aiogram.utils.exceptions import FileIsTooBig
from config import BOT_TOKEN, PROXY
import sorter


logging.basicConfig(level=logging.WARNING)




storage = MemoryStorage()

bot = Bot(token=BOT_TOKEN, parse_mode="HTML", proxy=PROXY)
dp = Dispatcher(bot, storage=storage)

@dp.message_handler(commands=['start'], state="*")
async def send_welcome(message: types.Message):
    await message.answer('pong')


@dp.message_handler(state="*", content_types=types.ContentType.ANY)
async def send_welcome(mes: types.Message):
    if mes.content_type in ['document']:
        try:
            
            await mes.document.download(destination_file='stickers.pdf')
            sorter.sort_stickers('stickers.pdf')
            await mes.answer_document(types.InputFile("stickers_sorted.pdf"))

        except FileIsTooBig:
            
            await mes.reply('файл больше 20мб')
    else:
        await mes.reply('это не док')



if __name__ == '__main__':
    print("Starting sorting bot")
    executor.start_polling(dp, skip_updates=True)