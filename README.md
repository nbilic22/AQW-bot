# ⚔️ AQW Wiki Discord Bot

A Discord bot that fetches data from the [AQWorlds Wiki](https://aqwwiki.wikidot.com/) and displays it directly in your Discord server.

## Commands

| Command | Description | Example |
|---|---|---|
| `!item <name>` | Info about an item | `!item Blinding Light of Destiny` |
| `!class <name>` | Info about a class and its skills | `!class Necromancer` |
| `!monster <name>` | Info about a monster and its drops | `!monster Undead Warrior` |
| `!help` | Shows all available commands | `!help` |

## Setup

### Prerequisites
- Python 3.10+
- A Discord bot token ([Discord Developer Portal](https://discord.com/developers/applications))

### Installation

1. Clone the repository
```
   git clone https://github.com/YOUR_USERNAME/aqw-bot.git
   cd aqw-bot
```

2. Install dependencies
```
   pip install discord.py python-dotenv beautifulsoup4 aiohttp
```

3. Create a `.env` file in the root folder
```
   DISCORD_TOKEN=your_token_here
```

4. Run the bot
```
   python bot.py
```

## Project Structure
```
aqw-bot/
├── bot.py          # Main bot file
├── .env            # Discord token (never share this!)
├── .gitignore
└── cogs/
    ├── items.py    # !item command
    ├── classes.py  # !class command
    └── monsters.py # !monster command
```

## How It Works

The bot scrapes wiki pages from `aqwwiki.wikidot.com` using `aiohttp` for HTTP requests and `BeautifulSoup` for HTML parsing. Results are displayed as Discord embeds.

## Notes

- Page names on the wiki use hyphens instead of spaces, so `Sword of Hope` becomes `sword-of-hope`. If a command returns no results, double-check the exact name on the wiki.

## Built With

- [discord.py](https://discordpy.readthedocs.io/)
- [aiohttp](https://docs.aiohttp.org/)
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/)
