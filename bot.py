import os
import random
import string
import discord
from discord.ext import tasks

TOKEN = os.getenv("DISCORD_BOT_TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID", "0"))

client = discord.Client(intents=discord.Intents.default())

@tasks.loop(seconds=60)
async def send_suggestion():
    channel = client.get_channel(CHANNEL_ID)
    if channel:
        chars = string.ascii_lowercase + string.digits
        username = ''.join(random.choices(chars, k=3))
        await channel.send(f"🎯 اقتراح يوزر: `{username}`")

@client.event
async def on_ready():
    print(f"Bot online: {client.user}")
    if not send_suggestion.is_running():
        send_suggestion.start()

client.run(TOKEN)
