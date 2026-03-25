import discord
from discord.ext import commands
import aiohttp
from bs4 import BeautifulSoup

BASE_URL = "https://aqwwiki.wikidot.com/"

def slugify(name: str) -> str:
    return name.lower().strip().replace(" ", "-")

async def fetch_wiki_page(slug: str):
    url = BASE_URL + slug
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"}
    async with aiohttp.ClientSession(headers=headers) as session:
        async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as r:
            if r.status != 200:
                return None, url
            return await r.text(), url

class Items(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="item")
    async def item(self, ctx, *, name: str):
        slug = slugify(name)
        html, url = await fetch_wiki_page(slug)

        if not html:
            await ctx.send(f"❌ Item **{name}** nije pronađen. Provjeri pravopis!")
            return

        soup = BeautifulSoup(html, "html.parser")
        content = soup.find(id="page-content")
        if not content:
            await ctx.send("❌ Greška pri čitanju stranice.")
            return

        title = soup.find("h1", id="page-title")
        title_text = title.get_text(strip=True) if title else name.title()

        # Izvuci podatke iz tablice
        fields = {}
        for row in content.find_all("tr"):
            cells = row.find_all("td")
            if len(cells) == 2:
                key = cells[0].get_text(strip=True).rstrip(":")
                val = cells[1].get_text(strip=True)
                fields[key] = val

        embed = discord.Embed(title=f"🗡️ {title_text}", url=url, color=0xFFD700)

        for key in ["Level", "Type", "Damage", "Element", "Rarity", "Price", "Sellback", "Location", "Description"]:
            if key in fields:
                embed.add_field(name=key, value=fields[key], inline=key not in ["Location", "Description"])

        img = content.find("img")
        if img and img.get("src"):
            src = img["src"]
            if src.startswith("//"):
                src = "https:" + src
            embed.set_thumbnail(url=src)

        embed.set_footer(text="AQWorlds Wiki")
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Items(bot))