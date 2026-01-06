import os
import discord
from dotenv import load_dotenv
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import asyncio
from riddles_api import get_brainteaser

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))

intents = discord.Intents.default()
client = discord.Client(intents=intents)

scheduler = AsyncIOScheduler()

@client.event
async def on_ready():
    print(f"Connecté en tant que {client.user}")
    channel = client.get_channel(CHANNEL_ID)
    await channel.send("✅ Bot connecté et prêt !")

    # Envoi immédiat pour test
    await send_brainteaser()

    scheduler.add_job(
        send_brainteaser,
        trigger="cron",
        hour=9,     # heure d'envoi (9h)
        minute=0
    )
    scheduler.start()

async def send_brainteaser():
    channel = client.get_channel(CHANNEL_ID)
    if channel:
        await channel.send(get_brainteaser())

client.run(TOKEN)
