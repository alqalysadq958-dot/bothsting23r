import os, json, re, asyncio
from pyrogram import Client
from config import API_ID, API_HASH, BOT_TOKEN, OWNER_ID, DEV_ZAID, storage

# القيم الافتراضية
if not storage.get(f"{DEV_ZAID}:botkey"):
    storage.set(f"{DEV_ZAID}:botkey", "⚡")
if not storage.get(f"{DEV_ZAID}botname"):
    storage.set(f"{DEV_ZAID}botname", "ملك المجال")
if not storage.get(f"{DEV_ZAID}botchannel"):
    storage.set(f"{DEV_ZAID}botchannel", "sadeiq")

app = Client(
    f"{DEV_ZAID}_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
    plugins=dict(root="Plugins")
)

def find_urls(text):
    pattern = r"(?i)\b((?:https?://|www\d{0,3}[.]|[a-z0-9.\-]+[.][a-z]{2,4}/)(?:[^\s()<>]+|\(([^\s()<>]+|(\([^\s()<>]+\)))*\))+(?:\(([^\s()<>]+|(\([^\s()<>]+\)))*\)|[^\s!()\[\]{};:'\".,<>?«»“”‘’]))"
    return [x[0] for x in re.findall(pattern, text)]

async def start_bot():
    print("[===========================]")
    print("🔮 Bot is starting...")
    print("[===========================]")
    await app.start()
    me = await app.get_me()
    print(f"✅ Bot @{me.username} is running!")
    print(f"👑 Owner ID: {OWNER_ID}")
    await asyncio.Event().wait()

def run():
    # إنشاء حلقة حدث جديدة (تتجنب مشكلة الخيط)
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        loop.run_until_complete(start_bot())
    finally:
        loop.close()

if __name__ == "__main__":
    run()