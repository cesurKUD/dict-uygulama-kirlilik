import discord 
import os 
import random 
import requests
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!",intents=intents)


@bot.event
async def on_ready():
    print("bot giriş yapti")

@bot.command()
async def info(ctx):
    await ctx.send("Selam,Ben şu konularda bilgi verebilen bir discord botuyum:1)oyun sektörü ne kadar su harcar?    2)Film sektörü ne kadar su harcar?     3)Müzik sektörü ne kadar su harcar?   4) Tekstil sektörü ne kadar su harcar?   5)Plastik ürünler kaç yılda yok olur?        6)Honorable mention:Evrim ağacı videosu assemble           7)Eee, napalım peki?        ,bilgi almak için ! koyup sayı numarısını yazıyla yaz,türkçe karaktersiz ve BÜYÜK karaktersiz")





@bot.command()
async def bir(ctx):
    await ctx.send("Oyun:	Donanim (Çip) Üretimi ve Sunucular	~250 Milyar Litre/Yıl")
    with open(f'images/oyun.webp', 'rb') as f:
        # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        picture = discord.File(f)
   # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)


@bot.command()
async def iki(ctx):
    await ctx.send("Film / Yayın	Veri Merkezleri ve Büyük Setler	~70 Milyar Litre")
    with open(f'images/film.webp', 'rb') as f:
        # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        picture = discord.File(f)
   # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)

@bot.command()
async def uc(ctx):
    await ctx.send("Müzik	Festivaller ve Konser Alanları	~10-15 Milyar Litre")
    with open(f'images/muzik.webp', 'rb') as f:
        # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        picture = discord.File(f)
   # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)

@bot.command()
async def dort(ctx):
    await ctx.send("Tekstil	Tarım ve Boyama İşlemleri	~93 Trilyon Litre")
    with open(f'images/tekstil.webp', 'rb') as f:
        # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        picture = discord.File(f)
   # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)

@bot.command()
async def bes(ctx):
    with open(f'images/kirlilik.webp', 'rb') as f:
        # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        picture = discord.File(f)
   # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)

@bot.command()
async def alti(ctx):
        await ctx.send("https://www.youtube.com/watch?v=E41paH1zKmQ&t=1045s")

@bot.command()
async def yedi(ctx):
    await ctx.send("Samimi konuşursam,tamam uğraşın israf etmeyin de asıl yapacağınız şey bunu düzeltebilecek insanları gerekli yerlere getirmek.gerekirse oy vererek,gerekirse bağışla vb")
    with open(f'images/idc.webp', 'rb') as f:
        # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        picture = discord.File(f)
   # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)






bot.run("token")
