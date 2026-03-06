import discord
from discord.ext import commands
import os
from model import get_class

intents = discord.Intents.default()
intents.message_content = True

botas = commands.Bot(command_prefix='!', intents=intents)

if not os.path.exists("img"):
    os.makedirs("img")

@botas.command()
async def check(ctx):
    if not ctx.message.attachments:
        await ctx.send("No se ha subido ninguna imagen")
        return

    for file in ctx.message.attachments:
        filename = file.filename
        await file.save(f"img/{filename}")

    await ctx.send(get_class(model_path="keras_Model.h5", labels_path="labels.txt", image_path=f"img/{filename}"))
    await ctx.send("¡Imagen procesada! Puedes subir otra imagen para analizarla.")

@botas.event
async def on_ready():
    print("=================================")
    print(f"Conectado como {botas.user}")
    print("=================================")

botas.run("")