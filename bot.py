import discord
from discord.ext import commands
import random
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum! bana çöplerin geri dönüşüp dönüşümeyeceğini sorabilirsin.')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def camlar_donusurmu(ctx):
    await ctx.send("Evet camlar dönüşür")

@bot.command()
async def plastik_donusurmu(ctx):
    await ctx.send("Evet plastikler dönüşür")

@bot.command()
async def metal_donusurmu(ctx):
    await ctx.send("Evet metaller dönüşür")

@bot.command()
async def kagitlar_donusurmu(ctx):
    await ctx.send("Evet kağıtlar dönüşür")

@bot.command()
async def piller_donusurmu(ctx):
    await ctx.send("Evet piller dönüşür")

@bot.command()
async def yaglar_donusurmu(ctx):
    await ctx.send("Evet bağzı yağlar dönüşür")

@bot.command()
async def elektronikler_donusurmu(ctx):
    await ctx.send("Evet bağzı elektronikler dönüşür")

@bot.command()
async def yemek_artiklari_donusurmu(ctx):
    await ctx.send("Hayır yemek artıkları dönüşmez")

@bot.command()
async def mem(ctx):
    img_name = random.choice(os.listdir('images'))
    with open(f'images/{img_name}', 'rb') as f:
        picture = discord.File(f)
 
    await ctx.send(file=picture)
