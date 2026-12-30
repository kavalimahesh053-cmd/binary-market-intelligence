import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to Binary Market Intelligence!\n\n"
        "Educational Paper Analysis Bot\n\n"
        "/market - Market overview\n"
        "/analysis - Sample analysis\n"
        "/history - Prediction history\n"
        "/help - Help"
    )

async def market(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "MARKET MONITOR\n"
        "Status: Demo mode\n"
        "Live data: Not connected yet"
    )

async def analysis(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "SAMPLE ANALYSIS\n\n"
        "Market: EUR/USD\n"
        "Observation: UP ↑\n"
        "RSI: 62\n"
        "EMA: Bullish\n"
        "MACD: Positive\n\n"
        "This is simulated data, not a live signal."
    )

async def history(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "ANALYSIS HISTORY\n"
        "No predictions recorded yet."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Use /market, /analysis and /history "
        "to explore the educational bot."
    )

def main():
    token = os.environ.get("BOT_TOKEN")

    if not token:
        raise RuntimeError("BOT_TOKEN is not configured.")

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("market", market))
    app.add_handler(CommandHandler("analysis", analysis))
    app.add_handler(CommandHandler("history", history))
    app.add_handler(CommandHandler("help", help_command))

    app.run_polling()

if __name__ == "__main__":
    main()
