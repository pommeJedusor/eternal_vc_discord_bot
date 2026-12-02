import os

import discord
from discord.channel import VoiceChannel
from discord.ext import commands
from dotenv import load_dotenv


def get_env_token(name: str) -> str:
    token = os.getenv(name)
    if token is None:
        print(f"Please set a {name}")
        exit()
    return token


load_dotenv()
TOKEN = get_env_token("TOKEN")
CHANNEL_ID = int(get_env_token("CHANNEL_ID"))

intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready() -> None:
    channel = bot.get_channel(CHANNEL_ID)
    if channel is None:
        print("channel not found")
        return
    elif not isinstance(channel, VoiceChannel):
        print("channel is not vc")
        return
    print("tries to connect to ", channel.name)
    try:
        await channel.connect(self_deaf=True, self_mute=True)
        print("connected to vc")
    except Exception as e:
        print("failed to connect to vc:", repr(e))


bot.run(TOKEN)
