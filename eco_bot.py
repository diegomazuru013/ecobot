import discord
from discord.ext import commands
import random
import os

# la variabile intents contiene i permessi al bot
intents = discord.Intents.default()
# abilita il permesso a leggere i contenuti dei messaggi
intents.message_content = True
# crea un bot e passa gli indents
bot = commands.Bot(command_prefix='', intents=intents)

@bot.event
async def on_ready():
    print(f'Abbiamo fatto l\'accesso come {bot.user}')

@bot.command()
async def ciao(ctx,nome=""):
    await ctx.send(f'Ciao! {nome}')
    await ctx.send("benvenuto nel nostro server sull'inquinamento")
    await ctx.send("se vuoi tutti i comandi basta che mi scrivi myhelp'")

@bot.command()
async def myhelp(ctx):
    await ctx.send("info:con questo comando saprai (quasi) tutto sull'inquinamento")
    await ctx.send("curiosita:sono curiosità per non i deboli di cuore")

@bot.command()
async def curiosita(ctx):
    lista =[
        "Quasi l'intera umanità respira aria tossica",
        "Causa oltre 8 milioni di morti premature ogni anno",
        "Cucinare con legna o carbone inquina l'interno delle case",
        "È tra le aree con l'aria peggiore d'Europa per via del ristagno geografico",
        "Negli scorsi decenni le città erano più inquinate da zolfo rispetto a oggi"
    ]
    random_info=random.choice(lista)
    await ctx.send(random_info)

@bot.command()
async def info(ctx):
    await ctx.send("L'inquinamento è l'alterazione dannosa dell'equilibrio naturale del nostro pianeta causata dall'uomo, un fenomeno che trasforma risorse vitali come l'aria, l'acqua e la terra in minacce per la salute di tutti gli esseri viventi.")

@bot.command()
async def calendario(ctx):
    with open("calendario.png","rb")as f:
        discord_file=discord.File(f)
    await ctx.send(file=discord_file)

bot.run("your token")  # inserisci il token del tuo bot
