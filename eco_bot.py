import discord
from discord.ext import commands
import random
import os


# La variabile intents contiene i permessi del bot
intents = discord.Intents.default()

# Abilita il permesso di leggere i contenuti dei messaggi
intents.message_content = True

# Crea il bot
bot = commands.Bot(command_prefix='', intents=intents)

lingua = "it"


@bot.event
async def on_ready():
    print(f'Abbiamo fatto l\'accesso come {bot.user}')



# SCELTA DELLA LINGUA


@bot.command()
async def ciao(ctx, nome=""):
    await ctx.send("lingua: italiano o inglese")


@bot.command()
async def Ciao(ctx, nome=""):
    await ctx.send("lingua: italiano o inglese")


@bot.command()
async def hello(ctx, nome=""):
    await ctx.send("language: italiano or english")


@bot.command()
async def Hello(ctx, nome=""):
    await ctx.send("language: italiano or english")



# ITALIANO


@bot.command()
async def italiano(ctx, nome=""):
    global lingua
    lingua = "it"



    await ctx.send("lingua: italiano")
    await ctx.send(f"Ciao! {nome}")
    await ctx.send("Benvenuto nel nostro server sull'inquinamento!")
    await ctx.send("Se vuoi tutti i comandi basta che mi scrivi 'aiuto'.")


@bot.command()
async def Italiano(ctx, nome=""):
    global lingua
    lingua = "it"



    await ctx.send("lingua: italiano")
    await ctx.send(f"Ciao! {nome}")
    await ctx.send("Benvenuto nel nostro server sull'inquinamento!")
    await ctx.send("Se vuoi tutti i comandi basta che mi scrivi 'aiuto'.")



# ENGLISH

@bot.command()
async def english(ctx, nome=""):
    global lingua
    lingua = "en"

    await ctx.send("Language: English")
    await ctx.send(f"Hello! {nome}")
    await ctx.send("Welcome to our server about pollution!")
    await ctx.send("If you want all the commands, just write 'myhelp'.")


@bot.command()
async def English(ctx, nome=""):
    global lingua
    lingua = "en"

    await ctx.send("Language: English")
    await ctx.send(f"Hello! {nome}")
    await ctx.send("Welcome to our server about pollution!")
    await ctx.send("If you want all the commands, just write 'myhelp'.")

@bot.command()
async def aiuto(ctx):
    await ctx.send("info: con questo comando saprai (quasi) tutto sull'inquinamento")
    await ctx.send("curiosita: sono curiosità sull'inquinamento")
    await ctx.send("calendario: ti mostrerò il calendario dell'inquinamento")
@bot.command()
async def Aiuto(ctx):
    await ctx.send("info: con questo comando saprai (quasi) tutto sull'inquinamento")
    await ctx.send("curiosita: sono curiosità sull'inquinamento")
    await ctx.send("calendario: ti mostrerò il calendario dell'inquinamento")

@bot.command()
async def myhelp(ctx):
    await ctx.send("information: with this command you will learn (almost) everything about pollution")
    await ctx.send("funfacts: interesting facts about pollution")
    await ctx.send("calendar: I will show you the pollution calendar")

@bot.command()
async def Myhelp(ctx):
    await ctx.send("information: with this command you will learn (almost) everything about pollution")
    await ctx.send("funfacts: interesting facts about pollution")
    await ctx.send("calendar: I will show you the pollution calendar")


@bot.command()
async def curiosita(ctx):
    lista = [
        "Quasi l'intera umanità respira aria tossica.",
        "L'inquinamento causa oltre 8 milioni di morti premature ogni anno.",
        "Cucinare con legna o carbone può inquinare l'interno delle case.",
        "La Pianura Padana è tra le aree con l'aria peggiore d'Europa a causa del ristagno dell'aria.",
        "Negli scorsi decenni le città erano più inquinate dallo zolfo rispetto a oggi."
    ]

    random_info = random.choice(lista)
    await ctx.send(random_info)


@bot.command()
async def Curiosita(ctx):
    lista = [
        "Quasi l'intera umanità respira aria tossica.",
        "L'inquinamento causa oltre 8 milioni di morti premature ogni anno.",
        "Cucinare con legna o carbone può inquinare l'interno delle case.",
        "La Pianura Padana è tra le aree con l'aria peggiore d'Europa a causa del ristagno dell'aria.",
        "Negli scorsi decenni le città erano più inquinate dallo zolfo rispetto a oggi."
    ]

    random_info = random.choice(lista)
    await ctx.send(random_info)


@bot.command()
async def funfacts(ctx):
    lista = [
        "Almost the entire world's population breathes polluted air.",
        "Pollution causes more than 8 million premature deaths every year.",
        "Cooking with wood or coal can pollute the air inside homes.",
        "The Po Valley is one of the areas with the worst air quality in Europe because of poor air circulation.",
        "In previous decades, cities were more polluted by sulfur than they are today."
    ]

    random_info = random.choice(lista)
    await ctx.send(random_info)


@bot.command()
async def Funfacts(ctx):
    lista = [
        "Almost the entire world's population breathes polluted air.",
        "Pollution causes more than 8 million premature deaths every year.",
        "Cooking with wood or coal can pollute the air inside homes.",
        "The Po Valley is one of the areas with the worst air quality in Europe because of poor air circulation.",
        "In previous decades, cities were more polluted by sulfur than they are today."
    ]

    random_info = random.choice(lista)
    await ctx.send(random_info)




@bot.command()
async def info(ctx):
    await ctx.send(
        "L'inquinamento è l'alterazione dannosa dell'equilibrio naturale "
        "del nostro pianeta causata dall'uomo. Trasforma risorse vitali "
        "come l'aria, l'acqua e la terra in minacce per la salute di tutti "
        "gli esseri viventi. Se vuoi più informazioni, scrivi 'link'."
    )


@bot.command()
async def Info(ctx):
    await ctx.send(
        "L'inquinamento è l'alterazione dannosa dell'equilibrio naturale "
        "del nostro pianeta causata dall'uomo. Trasforma risorse vitali "
        "come l'aria, l'acqua e la terra in minacce per la salute di tutti "
        "gli esseri viventi. Se vuoi più informazioni, scrivi 'link'."
    )


@bot.command()
async def information(ctx):
    await ctx.send(
        "Pollution is the harmful alteration of the natural balance "
        "of our planet caused by human activity. It transforms vital "
        "resources such as air, water and land into threats to the health "
        "of all living beings. If you want more information, type 'link'."
    )


@bot.command()
async def Information(ctx):
    await ctx.send(
        "Pollution is the harmful alteration of the natural balance "
        "of our planet caused by human activity. It transforms vital "
        "resources such as air, water and land into threats to the health "
        "of all living beings. If you want more information, type 'link'."
    )


@bot.command()
async def calendario(ctx):
    with open("calendario.png", "rb") as f:
        discord_file = discord.File(f)

    await ctx.send(file=discord_file)


@bot.command()
async def Calendario(ctx):
    with open("calendario.png", "rb") as f:
        discord_file = discord.File(f)

    await ctx.send(file=discord_file)


@bot.command()
async def calendar(ctx):
    with open("calendar.png", "rb") as f:
        discord_file = discord.File(f)

    await ctx.send(file=discord_file)


@bot.command()
async def Calendar(ctx):
    with open("calendar.png", "rb") as f:
        discord_file = discord.File(f)

    await ctx.send(file=discord_file)




@bot.command()
async def link(ctx):
    await ctx.send("Il link sarà mandato:")
    await ctx.send(
        "https://sinacloud.isprambiente.it/portal/apps/storymaps/"
        "stories/261e8d026acd4688b0ab05d361a88038"
    )


@bot.command()
async def Link(ctx):
    await ctx.send("Il link sarà mandato:")
    await ctx.send(
        "https://sinacloud.isprambiente.it/portal/apps/storymaps/"
        "stories/261e8d026acd4688b0ab05d361a88038"
    )


bot.run("your token")  # inserisci il token del tuo bot
