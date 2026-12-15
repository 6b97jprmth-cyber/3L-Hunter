
import discord
import random
import string
import os

TOKEN = os.getenv("DISCORD_BOT_TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID", "0"))

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Bot online: {client.user}")
    channel = client.get_channel(CHANNEL_ID)

    if channel is None:
        print("Channel not found")
        return

    chars = string.ascii_lowercase + string.digits
    while True:
        username = ''.join(random.choices(chars, k=3))
        await channel.send(f"🎯 اقتراح يوزر: `{username}`")
        await asyncio.sleep(60)

import asyncio

client.run(TOKEN)

