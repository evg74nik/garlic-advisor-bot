import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from datetime import datetime
import pandas as pd
import numpy as np

# Логирование (для Railway)
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

TOKEN = os.getenv("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Привет! Я бот, который помогает определить оптимальные сроки посадки чеснока 🌱.\n"
                                    "Напиши /advice чтобы получить прогноз на этот год.")

async def advice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Здесь пока простой пример — позже можно подключить исторические данные
    today = datetime.today()
    # Примитивная модель прогноза
    garlic_date = datetime(today.year, 10, 30)
    days_left = (garlic_date - today).days

    text = f"📊 Прогноз: сажать чеснок стоит примерно {garlic_date.strftime('%d.%m.%Y')}.\n"
    if days_left > 0:
        text += f"⏳ Осталось примерно {days_left} дней."
    else:
        text += "✅ Уже пора сажать чеснок!"

    await update.message.reply_text(text)

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("advice", advice))

    app.run_polling()

if __name__ == "__main__":
    main()
