import hashlib
import re
from typing import Optional, Tuple
from urllib.parse import urlparse

from .config import SHORTENER_BASE_URL, SUPPORTED_STORES


URL_REGEX = re.compile(r"https?://[^\s]+", re.IGNORECASE)


def extract_first_url(text: str) -> Optional[str]:
    if not text:
        return None
    match = URL_REGEX.search(text)
    return match.group(0) if match else None


def get_domain_from_url(url: str) -> Optional[str]:
    try:
        parsed = urlparse(url)
        host = parsed.hostname or ""
        if host.startswith("www."):
            host = host[4:]
        return host or None
    except Exception:
        return None


def detect_supported_store(domain: str) -> Optional[Tuple[str, int]]:
    if not domain:
        return None
    for store_domain, meta in SUPPORTED_STORES.items():
        if domain.endswith(store_domain):
            rate = int(meta.get("cashback_rate", 0))
            return store_domain, rate
    return None


def generate_short_link(original_url: str) -> str:
    digest = hashlib.md5(original_url.encode("utf-8")).hexdigest()[:8]
    return f"{SHORTENER_BASE_URL}/{digest}"


def supported_stores_list() -> str:
    stores = sorted(SUPPORTED_STORES.keys())
    return "\n".join(f"• {s}" for s in stores)