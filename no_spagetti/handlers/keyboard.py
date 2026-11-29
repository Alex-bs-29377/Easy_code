from vkbottle import Bot, Keyboard, KeyboardButtonColor, Text
from vkbottle.bot import Message


kb = Keyboard(one_time=False, inline=False)
kb_2 = Keyboard(one_time=False, inline=True)

kb.add(Text("Правила", payload={"action": "rules"}), color = KeyboardButtonColor.PRIMARY)  # 
kb.add(Text("Помощь", payload={"action": "help"}), color = KeyboardButtonColor.PRIMARY)  # 
kb.row()
kb.add(Text("Начать"), color = KeyboardButtonColor.POSITIVE)

kb_2.add(Text("Назад в меню", payload={"action": "back_menu"}), color = KeyboardButtonColor.NEGATIVE)


MAIN_KB = kb.get_json()
MAIN_KB_2 = kb_2.get_json()

# Суть: Дать пользователю возможность возвращаться к главному выбору после выполнения действия.
# Что сделать: После ответа «Правила» или «Помощь» показать кнопку «Назад в меню», 
# которая снова отправляет основную клавиатуру.

def start_func(bot:Bot):

    @bot.on.message(text = ["меню", "Меню", "МЕНЮ"])
    async def show_menu(message:Message):
        await message.answer("Выберете действия", keyboard=MAIN_KB)

    @bot.on.message(payload={"action": "rules"})
    async def show_rules(message:Message):
        await message.answer("Правила:\n1. Не спамить\n2. Не оскорблять участников\n3. Соблюдать тему беседы", keyboard=MAIN_KB_2)


    @bot.on.message(payload={"action": "help"})
    async def show_help(message:Message):
        await message.answer("Нажмите 'Праавила', чтобы проситать правила чата\nНажмите 'Начать', чтобы запустить бота", keyboard=MAIN_KB_2)


    @bot.on.message(text = "Начать")
    async def start(message:Message):
        await message.answer("Начинаем работу!")



