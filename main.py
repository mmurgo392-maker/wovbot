import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

# Dati fake iniziali (poi li colleghi al tuo sistema)
phase_data = {
    "phase": 3,
    "xp": 12450,
    "max_xp": 18000
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot clan attivo ✅")

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    missing = phase_data["max_xp"] - phase_data["xp"]
    await update.message.reply_text(
        f"🎯 Fase: {phase_data['phase']}\n"
        f"📊 XP: {phase_data['xp']} / {phase_data['max_xp']}\n"
        f"➡️ Mancano: {missing} XP"
    )

async def skip(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if phase_data["xp"] >= phase_data["max_xp"]:
        phase_data["phase"] += 1
        phase_data["xp"] = 0
        phase_data["max_xp"] += 5000
        await update.message.reply_text("⏭ Fase avanzata!")
    else:
        await update.message.reply_text("❌ XP non ancora sufficiente")

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("skip", skip))

    app.run_polling()

if __name__ == "__main__":
    main()