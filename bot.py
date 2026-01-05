import os
from telethon import TelegramClient
from telethon.sessions import StringSession
import asyncio

api_id = int(os.getenv("API_ID", "0"))
api_hash = os.getenv("API_HASH", "API_HASH_HERE")
session_string = os.getenv("SESSION", "1BVtsOKsBu6tdZGspLG_yYguUVSyTBqud9pjv4MAN-qf0iayMtfIu_nsoj2Qdx58r0KOg7f6QUpYJZKlj6BEX1NSEHiRor7T11mxPba44m_rrlXZMgBO1Y1ad_mh3fWXpAvp-m1cCJuynoISax4MIN-WgeUCK9G6UkYb7PZgF8MMXC9oR4fVUHaFJSfXccx1quz1u5jhicHdp-dMlp7vRQh88YDYQ-zN-mkiEY6bdYB9zwDZenhyyB5VX-v1qfAu-dNi07fa8MVf3Sg8tZki5-pOlC3aqohLse2ELCo9iA8wxL2VrDMA1HahZxjXqU5hjFGGede_MSoaEr_Bic00xwzr65uhxYCo=")
group_link = os.getenv("GROUP_LINK", "")

if not api_id or not api_hash or not session_string or not group_link:
    print("⚠️ المتغيرات غير مكتملة، تأكد من إضافتها في الموقع")
else:
    client = TelegramClient(
        StringSession(session_string),
        api_id,
        api_hash
    )

    sent_ids = set()

    async def main():
        await client.start()
        print("✅ تم تسجيل الدخول")

        saved = await client.get_entity("me")
        group = await client.get_entity(group_link)

        print("🚀 بدأ نقل الفيديوهات...")

        while True:
            try:
                async for msg in client.iter_messages(saved, reverse=True):
                    if not msg.video:
                        continue
                    if msg.id in sent_ids:
                        continue

                    await client.send_file(group, msg.video, caption=msg.text or "")
                    sent_ids.add(msg.id)

                    await asyncio.sleep(10)

                await asyncio.sleep(30)

            except Exception as e:
                print(f"⚠️ خطأ: {e}")
                await asyncio.sleep(15)

    client.loop.run_until_complete(main())
