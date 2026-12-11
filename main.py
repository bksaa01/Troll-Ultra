# main.py - exteraGram / AyuGram Android
__version__ = "1.5"
__author__ = "swin"

import random
import asyncio
from telethon import events

# --- КОНФИГ ---
PREFIX = "."  # Префикс команд

# База шаблонов (можно менять через команды .addshabl)
TEMPLATES = {
    "1": "че в хуй сказал я под ником а ты кто",
    "2": "ты мне в рот базаришь или под инициалом матери соври",
    "3": "кому ты это пишешь если все ники мои до и после",
    "4": "с какими словами ты отдал свое тело маме под ником",
    "5": "кем мой хуй во рту твоей мамы представился",
    "6": "что ты сказал отцу когда я тебя в рот ебал",
    "7": "подтверди провой что твоя мать шлюха а я бог лжи",
    "8": "какими самокомандами мы выебали твою мать под ником соври",
    "9": "кому говорю когда ебу че матери в хуй сказал",
    "10": "первое слово после хуя говори бате в хуй"
}

# Хранилище для спама, чтобы можно было остановить
SPAM_TASKS = {}

def register(client):
    
    # 1. Отправить шаблон или свой текст
    @client.on(events.NewMessage(outgoing=True, pattern=rf'^{PREFIX}t (\S+)'))
    async def send_troll(event):
        arg = event.pattern_match.group(1)
        text = TEMPLATES.get(arg, arg)
        await event.delete()
        
        # Если это реплай на сообщение, отвечаем на него, иначе просто в чат
        if event.reply_to_msg_id:
            await event.respond(text, reply_to=event.reply_to_msg_id)
        else:
            await event.respond(text)

    # 2. Спам с рандомной задержкой (не дает антиспаму спалить)
    @client.on(events.NewMessage(outgoing=True, pattern=rf'^{PREFIX}spam (\S+) (\d+)'))
    async def spam_cmd(event):
        arg = event.pattern_match.group(1)
        count = int(event.pattern_match.group(2))
        text = TEMPLATES.get(arg, arg)
        chat_id = event.chat_id
        
        await event.delete()
        msg = await event.respond(f"Запустил спам: {count} раз")
        
        for _ in range(count):
            await client.send_message(chat_id, text)
            await asyncio.sleep(random.uniform(0.3, 0.8))
            
        await msg.delete()

    # 3. Добавить новый шаблон прямо в чате
    @client.on(events.NewMessage(outgoing=True, pattern=rf'^{PREFIX}add (\d+) (.+)'))
    async def add_template(event):
        num = event.pattern_match.group(1)
        text = event.pattern_match.group(2)
        
        TEMPLATES[num] = text
        await event.delete()
        await event.respond(f"Шаблон {num} сохранен.")

    # 4. Удалить шаблон
    @client.on(events.NewMessage(outgoing=True, pattern=rf'^{PREFIX}del (\d+)'))
    async def del_template(event):
        num = event.pattern_match.group(1)
        if num in TEMPLATES:
            del TEMPLATES[num]
            await event.delete()
            await event.respond(f"Шаблон {num} удален.")

    # 5. Рандомный панч из базы
    @client.on(events.NewMessage(outgoing=True, pattern=rf'^{PREFIX}rand'))
    async def random_troll(event):
        text = random.choice(list(TEMPLATES.values()))
        await event.delete()
        await event.respond(text)

    # 6. Троллинг в ответ на реплай (цепляется к его сообщению)
    @client.on(events.NewMessage(outgoing=True, pattern=rf'^{PREFIX}r$'))
    async def reply_troll(event):
        if event.reply_to_msg_id:
            text = random.choice(list(TEMPLATES.values()))
            await event.delete()
            await event.respond(text, reply_to=event.reply_to_msg_id)
