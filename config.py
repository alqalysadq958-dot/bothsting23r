import os
from storage import SimpleStorage

# بيانات البوت (يمكنك تركها كما هي أو استخدام متغيرات البيئة)
API_ID = int(os.environ.get("API_ID", 1724716))
API_HASH = os.environ.get("API_HASH", "00b2d8f59c12c1b9a4bc63b70b461b2f")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "8509187930:AAHChZHtkQcHcWNWUaffzheRFLqV1YkyHXk")
OWNER_ID = int(os.environ.get("OWNER_ID", 7939265907))

DEV_ZAID = BOT_TOKEN.split(':')[0]

# إنشاء كائن التخزين وتعيينه كـ r (لتوافق مع الكود القديم في Plugins)
storage = SimpleStorage('bot_data.json')
r = storage   # هذا يجعل 'r' متاحاً لملفات Plugins