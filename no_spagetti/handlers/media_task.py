from vkbottle import Bot
from vkbottle.bot import Message


def start_func(bot: Bot):
    @bot.on.message()
    async def media_handler(message: Message):
        if not message.attachments:
            await message.answer("Пришлите контент: фотографию, документ или стикер")
            return

        for attachment in message.attachments:
            if attachment.type == "photo":
                await message.answer("Это фотография")
                return
            elif attachment.type == "doc":
                await message.answer("Это документ")
                return
            elif attachment.type == "sticker":
                await message.answer("Это стикер")
                return

        await message.answer("Вложение, которое я пока не умею обрабатывать")