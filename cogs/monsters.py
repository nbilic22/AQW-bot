import discord
from discord.ext import commands
import aiohttp
from bs4 import BeautifulSoup

BASE_URL = "https://aqwwiki.wikidot.com/"

def slugify(name: str) -> str:
    return name.lower().strip().replace(" ", "-")

class Monsters(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="monster")
    async def monster(self, ctx, *, name: str):
        slug = slugify(name)
        url = BASE_URL + slug
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"}
        async with aiohttp.ClientSession(headers=headers) as session:
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as r:
                if r.status != 200:
                    await ctx.send(f"❌ Monster **{name}** nije pronađen!")
                    return
                html = await r.text()

        soup = BeautifulSoup(html, "html.parser")
        content = soup.find(id="page-content")
        title = soup.find("h1", id="page-title")
        title_text = title.get_text(strip=True) if title else name.title()

        embed = discord.Embed(title=f"👾 {title_text}", url=url, color=0xE74C3C)

        fields = {}
        for row in content.find_all("tr"):
            cells = row.find_all("td")
            if len(cells) == 2:
                key = cells[0].get_text(strip=True).rstrip(":")
                val = cells[1].get_text(strip=True)
                fields[key] = val

        for key in ["Level", "HP", "MP", "Damage", "Element", "Location", "Drops"]:
            if key in fields:
                embed.add_field(name=key, value=fields[key][:200], inline=key not in ["Location", "Drops"])

        img = content.find("img")
        if img and img.get("src"):
            src = img["src"]
            if src.startswith("//"):
                src = "https:" + src
            embed.set_thumbnail(url=src)

        embed.set_footer(text="AQWorlds Wiki")
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Monsters(bot))