import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

@bot.event
async def on_ready():
    for filename in os.listdir("./cogs"):
        if filename.endswith(".py"):
            await bot.load_extension(f"cogs.{filename[:-3]}")
    await bot.tree.sync()
    print(f"✅ Bot online kao {bot.user}")

@bot.command(name="help")
async def help_command(ctx):
    embed = discord.Embed(title="⚔️ AQW Bot", color=0x7289DA)
    embed.add_field(name="Komandi", value="""
`!item <ime>` — info o itemu
`!klasa <ime>` — info o klasi i skillovima
`!monster <ime>` — info o monsteru
`!quest <ime>` — info o questu
    """, inline=False)
    await ctx.send(embed=embed)

bot.run(os.getenv("DISCORD_TOKEN"))