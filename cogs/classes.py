import discord
from discord.ext import commands
import aiohttp
from bs4 import BeautifulSoup

BASE_URL = "https://aqwwiki.wikidot.com/"

def slugify(name: str) -> str:
    return name.lower().strip().replace(" ", "-")

class Classes(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="class")
    async def klasa(self, ctx, *, name: str):
        slug = slugify(name)
        url = BASE_URL + slug
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"}
        async with aiohttp.ClientSession(headers=headers) as session:
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as r:
                if r.status != 200:
                    await ctx.send(f"❌ Klasa **{name}** nije pronađena!")
                    return
                html = await r.text()

        soup = BeautifulSoup(html, "html.parser")
        content = soup.find(id="page-content")
        title = soup.find("h1", id="page-title")
        title_text = title.get_text(strip=True) if title else name.title()

        embed = discord.Embed(title=f"🧙 {title_text}", url=url, color=0x9B59B6)

        # Skillovi — traži h2/h3 naslove s opisom
        skills = []
        for tag in content.find_all(["h2", "h3"]):
            skill_name = tag.get_text(strip=True)
            desc_tag = tag.find_next_sibling()
            desc = desc_tag.get_text(strip=True) if desc_tag else ""
            if skill_name and len(skill_name) < 60:
                skills.append(f"**{skill_name}** — {desc[:120]}" if desc else f"**{skill_name}**")

        if skills:
            embed.add_field(name="⚡ Skillovi", value="\n".join(skills[:5]), inline=False)

        # Tablica podataka
        for row in content.find_all("tr"):
            cells = row.find_all("td")
            if len(cells) == 2:
                key = cells[0].get_text(strip=True).rstrip(":")
                val = cells[1].get_text(strip=True)
                if key in ["Mana", "Stats", "Location", "Rarity"]:
                    embed.add_field(name=key, value=val[:200], inline=True)

        img = content.find("img")
        if img:
            src = img.get("src") or img.get("data-src")
            if src:
                if src.startswith("//"):
                    src = "https:" + src
                embed.set_thumbnail(url=src)    

        embed.set_footer(text="AQWorlds Wiki")
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Classes(bot))