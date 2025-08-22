import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
ZINGOY_BASE_URL = os.getenv("ZINGOY_BASE_URL", "https://www.zingoy.com")
SHORTENER_BASE_URL = os.getenv("SHORTENER_BASE_URL", "https://zing.ly/s")

# Mock supported stores and cashback rates
SUPPORTED_STORES = {
    "amazon.in": {"cashback_rate": 8},
    "flipkart.com": {"cashback_rate": 8},
    "ajio.com": {"cashback_rate": 8},
    "myntra.com": {"cashback_rate": 8},
    "nykaa.com": {"cashback_rate": 8},
}