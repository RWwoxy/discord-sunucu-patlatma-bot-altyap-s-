import discord
from discord.ext import commands
import random
from datetime import timedelta

TOKEN = "BOT_TOKENİNİ_BURAYA_YAZ"
PREFIX = "P!"

intents = discord.Intents.all()
bot = commands.Bot(command_prefix=PREFIX, intents=intents)

# ================= BOT AÇILDI =================
@bot.event
async def on_ready():
    print(f"{bot.user} aktif!")
    await bot.change_presence(activity=discord.Game("Herkesle sohbet 🤖"))

# ================= YETKİ KONTROL =================
def yetkili_mi(ctx):
    bot_role = ctx.guild.me.top_role
    return ctx.author.top_role.position > bot_role.position

# ================= MODERASYON =================

@bot.command()
async def ban(ctx, member: discord.Member, *, sebep="Sebep yok"):
    if not yetkili_mi(ctx):
        return await ctx.reply("❌ Bu komutu sadece **botun rolünden YUKARIDA olanlar** kullanabilir.")
    await member.ban(reason=sebep)
    await ctx.send(f"🔨 {member} banlandı | {sebep}")

@bot.command()
async def kick(ctx, member: discord.Member, *, sebep="Sebep yok"):
    if not yetkili_mi(ctx):
        return await ctx.reply("❌ Yetkin yok.")
    await member.kick(reason=sebep)
    await ctx.send(f"👢 {member} atıldı | {sebep}")

@bot.command()
async def clear(ctx, adet: int):
    if not yetkili_mi(ctx):
        return await ctx.reply("❌ Yetkin yok.")
    if adet < 1 or adet > 100:
        return await ctx.reply("❌ 1-100 arası sayı gir.")
    await ctx.channel.purge(limit=adet + 1)
    msg = await ctx.send(f"🧹 {adet} mesaj silindi.")
    await msg.delete(delay=3)

@bot.command()
async def mute(ctx, member: discord.Member, dakika: int):
    if not yetkili_mi(ctx):
        return await ctx.reply("❌ Yetkin yok.")
    await member.timeout(discord.utils.utcnow() + timedelta(minutes=dakika))
    await ctx.send(f"🔇 {member} {dakika} dakika susturuldu.")

# ================= HERKESE AÇIK PATLAT =================

@bot.command()
async def patlat(ctx, *, mesaj: str):
    try:
        await ctx.message.delete()
    except:
        pass

    for _ in range(100):
        await ctx.send(mesaj)

# ================= SOHBET BOTU =================

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    msg = message.content.lower()

    if "selam" in msg or msg == "sa":
        await message.reply("👋 Selam!")
    elif "nasılsın" in msg:
        await message.reply("İyiyim 😎 Sen?")
    elif "bot" in msg and "iyi" in msg:
        await message.reply("Teşekkür ederim 😍")
    elif "küfür" in msg:
        await message.reply("🚫 Küfür etmeyelim.")
    elif msg.endswith("?"):
        await message.reply("🤔 Güzel soru.")
    else:
        cevaplar = [
            "😄 İlginç.",
            "Anlıyorum.",
            "Bence de.",
            "Devam et.",
            "🤖 Buradayım.",
            "Olabilir."
        ]
        await message.reply(random.choice(cevaplar))

    await bot.process_commands(message)

# ================= BOTU ÇALIŞTIR =================
bot.run(TOKEN)
