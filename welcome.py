import nextcord
from nextcord.ext import commands
from datetime import datetime, timedelta

TOKEN = "ใส่ TOKEN ของคุณ"
WELCOME_CHANNEL_ID = 1420812537427132487  # ID ช่องต้อนรับ

intents = nextcord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

recent_joins = {}

@bot.event
async def on_ready():
    print(f"🌸 บอทพร้อมแล้วในชื่อ {bot.user}")

@bot.event
async def on_member_join(member):
    now = datetime.utcnow()

    # ป้องกัน spam ภายใน 3 นาที
    if member.id in recent_joins and (now - recent_joins[member.id]) < timedelta(minutes=3):
        print(f"⚠️ ข้ามการส่งซ้ำให้ {member}")
        return
    recent_joins[member.id] = now

    channel = bot.get_channel(WELCOME_CHANNEL_ID)
    if not channel:
        print("❌ ไม่พบ channel ที่กำหนด")
        return

    # ข้อความแนวน่ารัก ญี่ปุ่น ลีน ๆ สวยงาม
    msg = (
        f"╭─♡・❥・♡─╮\n"
        f"🌷 ようこそ {member.mention} 🌷\n"
        f"Welcome to Jinzo’s Realm 🌸\n"
        f"╰─♡・❥・♡─╯"
    )

    # ส่งพร้อมรูป GIF น่ารัก
    await channel.send(msg)
    await channel.send("https://cdn.discordapp.com/attachments/1425528528220192809/1427453546235826186/moon-stars.gif?ex=68f0e576&is=68ef93f6&hm=37421ca99c233f8ab32abdebfb9e5c1069f35bef51078b0495cb8f66c85408ae&")

    print(f"✅ ส่งข้อความต้อนรับ {member} แล้ว")

bot.run(TOKEN)
