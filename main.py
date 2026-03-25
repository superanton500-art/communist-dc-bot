import discord
from discord import app_commands
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="/", intents=intents)

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    if "my" in message.content.lower() or "mine" in message.content.lower() or ("i" in message.content.lower() and "own" in message.content.lower()):
        await message.channel.send("CAPITALIST SCUM"+" "+message.author.mention)
        await message.delete()
    elif "our" in message.content.lower() or "comrade" in message.content.lower():
        await message.add_reaction("☭")
    await bot.process_commands(message)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f'Logged in as {bot.user}')

@bot.tree.command(name="contribute", description="Contribute to the cause")
async def contribute(interaction: discord.Interaction):
    await interaction.response.send_message("thanks for contributing, "+interaction.user.mention+"! COMRADE!!!")

bot.run('token')
