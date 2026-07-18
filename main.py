import discord
from discord.ext import commands
from discord import app_commands
from quest import QUESTS, PREQUEST, get_prequest, get_quest_name
from portal import PORTAL
import logging
from dotenv import load_dotenv
import os
from flask import Flask
from threading import Thread


load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

GUILD_ID = int(os.getenv('GUILD_ID')) if os.getenv('GUILD_ID') else None

@bot.event
async def on_ready():
    if GUILD_ID:
        guild = discord.Object(id=GUILD_ID)
        bot.tree.copy_global_to(guild=guild)
        await bot.tree.sync(guild=guild)
    else:
        await bot.tree.sync()
    print(f"Bot is online, {bot.user.name}")

@bot.tree.command(name="rep", description="Quest")
@app_commands.describe(quest="Quest Name")
async def rep(interaction: discord.Interaction, quest: int):
    quest_name = get_quest_name(quest)
    await interaction.response.send_message(f"***Quest: ***\n{quest_name}", ephemeral=True)

@bot.tree.command(name="pre", description="Prequest")
@app_commands.describe(prequest="Prequest Name")
async def pre(interaction: discord.Interaction, prequest: int):
    prequest_name = get_prequest(prequest)
    await interaction.response.send_message(f"***Prequest: ***\n{prequest_name}", ephemeral=True)

async def portal_autocomplete(interaction: discord.Interaction, current: str) -> list[app_commands.Choice[str]]:
    choices = []
    for key in PORTAL.keys():
        if current.lower() in key.lower():
            display_name = key.replace("\n", " | ")
            if len(display_name) > 100:
                display_name = display_name[:97] + "..."
            choices.append(app_commands.Choice(name=display_name, value=key))
    return choices[:25]


@bot.tree.command(name="portal", description="Portal")
@app_commands.describe(portal="Portal Name")
@app_commands.autocomplete(portal=portal_autocomplete)
async def portal(interaction: discord.Interaction, portal: str):
    portal_data = PORTAL.get(portal)
    if portal_data:
        response_text = "\n".join(str(item) for item in portal_data)
        await interaction.response.send_message(f"***Portal: ***\n{response_text}", ephemeral=True)
    else:
        await interaction.response.send_message("No portal found.", ephemeral=True)

    

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is running!"

def run():
    app.run(host="0.0.0.0", port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

keep_alive()
bot.run(token, log_handler=handler)

