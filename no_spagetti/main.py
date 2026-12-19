import ssl
import aiohttp
import asyncio

from vkbottle import Bot, API, AiohttpClient
from handlers import start, echo_bot, task1, task2, task3, task4, attach, action, state, keyboard, media_task, categories
import os
from dotenv import load_dotenv


load_dotenv()
TOKEN = os.getenv("VK_TOKEN")


async def main():
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE

    connector = aiohttp.TCPConnector(ssl=ssl_context)
    http_client = AiohttpClient(connector=connector)

    api = API(token=TOKEN, http_client=http_client)
    bot = Bot(api=api)

    
    # keyboard.start_func(bot)
    categories.start_func(bot)
    state.start_funk(bot)
    action.start_func(bot)
    # attach.start_func(bot)
    
    task4.start_func(bot)
    task2.start_func(bot)
    task3.start_func(bot)
    task1.start_func(bot)
    
    start.start_func(bot)

    media_task.start_func(bot) 
    
    # await echo_bot.echo_password(bot)
    
    await bot.run_polling()

if __name__ == "__main__":
    asyncio.run(main())
