import os
import json
from datetime import date
from telethon import TelegramClient, events
from dotenv import load_dotenv

load_dotenv()

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
SESSION_NAME = os.getenv("SESSION_NAME", "my_session")

AUTO_REPLY = """
Assalomu Alaykum!

Hozir telefonda emasman yoki bandman.
Xabaringizni ko'rishim bilan javob beraman!
"""

REPLIED_FILE = "replied_today.json"


def load_replied():
    try:
        with open(REPLIED_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        if data.get("date") != str(date.today()):
            return {}
        return data.get("users", {})
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_replied(users):
    with open(REPLIED_FILE, "w", encoding="utf-8") as f:
        json.dump({"date": str(date.today()), "users": users}, f)


replied_today = load_replied()

client = TelegramClient(SESSION_NAME, API_ID, API_HASH)


@client.on(events.NewMessage(incoming=True))
async def auto_reply_handler(event):
    if not event.is_private:
        return

    sender = await event.get_sender()
    if sender is None or sender.bot:
        return

    sender_id = str(sender.id)

    if sender_id not in replied_today:
        await event.reply(AUTO_REPLY)
        replied_today[sender_id] = True
        save_replied(replied_today)
        print(f"Javob yuborildi -> {sender.first_name} (ID: {sender_id})")
    else:
        print(f"O'tkazib yuborildi -> {sender.first_name} (bugun allaqachon javob berilgan)")


async def main():
    me = await client.get_me()
    print("Userbot ishga tushdi!")
    print(f"Akkaunt: {me.first_name} (@{me.username})")
    print("Xabar kutilmoqda...\n")
    await client.run_until_disconnected()


if __name__ == "__main__":
    with client:
        client.loop.run_until_complete(main())
