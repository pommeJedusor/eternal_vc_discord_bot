import asyncio
import os
import sys
from typing import Any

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


async def connect_to_channel(channel: VoiceChannel) -> None:
    print("tries to connect to ", channel.name)
    while True:
        try:
            await channel.connect(timeout=10, self_deaf=True, self_mute=True)
            print("connected to vc")
            break
        except asyncio.TimeoutError:
            print("failed to connect to vc", file=sys.stderr)
        except discord.errors.ClientException as e:
            print("failed to connect to vc:", repr(e), file=sys.stderr)
            await asyncio.sleep(1)


@bot.event
async def on_voice_state_update(member: Any, before: Any, after: Any) -> None:
    if (
        bot.user
        and member.id == bot.user.id
        and after.channel is None
        and before.channel is not None
    ):
        voice_channel = before.channel
        print("got disconnected from vc, tries to connect back")
        await connect_to_channel(voice_channel)


@bot.event
async def on_ready() -> None:
    channel = bot.get_channel(CHANNEL_ID)
    if channel is None:
        print("channel not found", file=sys.stderr)
        return
    elif not isinstance(channel, VoiceChannel):
        print("channel is not vc", file=sys.stderr)
        return
    await connect_to_channel(channel)


bot.run(TOKEN)
