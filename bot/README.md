# Zingoy Deals Telegram Bot (Prototype)

A Telegram bot prototype with WhatsApp-style quick replies.

## Features
- /start registration prompts with quick replies
- Greetings and small talk handlers
- URL parsing and supported store detection
- Mock link shortener
- Persistent menu: Generate Link | My Dashboard | Help

## Setup
1. Create environment file:
   ```bash
   cp .env.example .env
   # edit .env and set TELEGRAM_BOT_TOKEN
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the bot:
   ```bash
   python -m bot
   ```

## Environment Variables
- TELEGRAM_BOT_TOKEN: Telegram bot token from BotFather
- ZINGOY_BASE_URL: Base website URL (default: https://www.zingoy.com)
- SHORTENER_BASE_URL: Base for mock short links (default: https://zing.ly/s)

## Notes
- This prototype uses inline keyboards for quick replies and a persistent reply keyboard for the menu row.
- The shortener and store support checks are mocked for demonstration.