import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("TOKEN")

def get_oro():
    r = requests.get("https://data-asg.goldprice.org/dbXRates/USD", timeout=10)
    data = r.json()
    precio = data["items"][0]["xauPrice"]
    cambio = data["items"][0]["pcXau"]
    return precio, cambio

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🐂 Bienvenido a Toro Oro 💛\nEscribe /oro para ver el precio del oro.")

async def oro(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        precio, cambio = get_oro()
        await update.message.reply_text(f"💛 Oro hoy: ${precio:,.2f} USD/onza\nCambio 24h: {cambio}%")
    except:
        await update.message.reply_text("No pude obtener el precio ahora, intenta en un minuto.")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("oro", oro))
app.run_polling()
