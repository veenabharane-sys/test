import asyncio
import logging
import sys

from telegram.ext import ApplicationBuilder

from .config import TELEGRAM_BOT_TOKEN
from .handlers import register_handlers


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)


async def main() -> int:
    if not TELEGRAM_BOT_TOKEN:
        print("TELEGRAM_BOT_TOKEN is not set. Create .env and set the token.")
        return 1

    application = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
    register_handlers(application)

    print("Bot is starting... Press Ctrl+C to stop.")
    # python-telegram-bot v21+: use run_polling on Application
    try:
        await application.run_polling(close_loop=False)
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))