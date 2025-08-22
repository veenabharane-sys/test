import logging
from typing import Dict, Optional

from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.constants import ParseMode
from telegram.ext import ContextTypes

from .config import ZINGOY_BASE_URL
from .keyboards import (
    persistent_menu_keyboard,
    start_registration_keyboard,
    link_actions_keyboard,
    unsupported_store_keyboard,
)
from .utils import (
    extract_first_url,
    get_domain_from_url,
    detect_supported_store,
    generate_short_link,
    supported_stores_list,
)


logger = logging.getLogger(__name__)

# In-memory store for last generated link per user
user_last_link: Dict[int, str] = {}


async def _send_menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    try:
        await update.effective_chat.send_message(
            text="Generate Link | My Dashboard | Help",
            reply_markup=persistent_menu_keyboard(),
        )
    except Exception as exc:
        logger.exception("Failed to send menu: %s", exc)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    welcome = (
        "👋 Welcome to Zingoy Deals Bot!\n"
        "Earn cashback by generating links, tracking your rewards, and more.\n"
        "To continue, please register or sign up."
    )
    await update.message.reply_text(
        text=welcome,
        reply_markup=start_registration_keyboard(),
        parse_mode=ParseMode.MARKDOWN,
    )
    await _send_menu(update, context)


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (update.message.text or "").strip()
    lower = text.lower()

    # Greetings
    if lower in {"hi", "hello", "hey"}:
        await update.message.reply_text(
            text="Hi 👋 How can I help you today?",
            reply_markup=persistent_menu_keyboard(),
        )
        return

    if "how are you" in lower:
        await update.message.reply_text(
            text=(
                "I’m doing great 🚀 Thanks for asking!\n"
                "I can help you generate cashback links or check your rewards."
            ),
            reply_markup=persistent_menu_keyboard(),
        )
        return

    if "thank" in lower:
        await update.message.reply_text(
            text="You’re welcome 🙌 Happy to help!",
            reply_markup=persistent_menu_keyboard(),
        )
        return

    # Menu commands
    if lower == "generate link":
        await update.message.reply_text(
            text="Please paste a product link from a supported store.",
            reply_markup=persistent_menu_keyboard(),
        )
        return

    if lower == "my dashboard":
        markup = InlineKeyboardMarkup.from_button(
            button=dict_to_button({
                "text": "Open Dashboard",
                "url": f"{ZINGOY_BASE_URL}/dashboard",
            })
        )
        await update.message.reply_text(
            text="Open your Zingoy dashboard:",
            reply_markup=markup,
        )
        await _send_menu(update, context)
        return

    if lower == "help":
        await update.message.reply_text(
            text=(
                "Send me a product URL and I’ll generate a cashback link.\n"
                "Use the menu below to navigate."
            ),
            reply_markup=persistent_menu_keyboard(),
        )
        return

    # URL handling
    url = extract_first_url(text)
    if url:
        domain = get_domain_from_url(url)
        supported = detect_supported_store(domain or "")
        if supported:
            store_domain, rate = supported
            short = generate_short_link(url)
            user_last_link[update.effective_user.id] = short
            msg = (
                "🔗 Here’s your cashback link:\n"
                f"{short}\n"
                f"💰 Cashback Rate: {rate}%"
            )
            await update.message.reply_text(
                text=msg,
                reply_markup=link_actions_keyboard(),
            )
            await _send_menu(update, context)
            return
        else:
            await update.message.reply_text(
                text=(
                    "❌ Cashback isn’t available for this store.\n"
                    "Try another one or explore our supported partners."
                ),
                reply_markup=unsupported_store_keyboard(),
            )
            await _send_menu(update, context)
            return

    # Fallback
    await update.message.reply_text(
        text=(
            "I didn’t quite get that. Send a product URL or use the menu below."
        ),
        reply_markup=persistent_menu_keyboard(),
    )


def dict_to_button(d: dict):
    # Helper to construct InlineKeyboardButton from dict for brevity
    return InlineKeyboardMarkup([[InlineKeyboardButton(**d)]]).inline_keyboard[0][0]


async def on_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if not query:
        return
    data = query.data or ""
    await query.answer()

    if data == "reg_mobile":
        await query.message.reply_text(
            text=(
                "To register with mobile, please sign up on our website:"
            ),
            reply_markup=InlineKeyboardMarkup.from_button(
                dict_to_button({"text": "Signup on Zingoy", "url": f"{ZINGOY_BASE_URL}"})
            ),
        )
        await _send_menu(update, context)
        return

    if data == "reg_email":
        await query.message.reply_text(
            text=(
                "To register with email, please sign up on our website:"
            ),
            reply_markup=InlineKeyboardMarkup.from_button(
                dict_to_button({"text": "Signup on Zingoy", "url": f"{ZINGOY_BASE_URL}"})
            ),
        )
        await _send_menu(update, context)
        return

    if data == "gen_link":
        await query.message.reply_text(
            text="Please paste a product link from a supported store.",
            reply_markup=persistent_menu_keyboard(),
        )
        return

    if data == "view_supported":
        await query.message.reply_text(
            text=f"Supported stores:\n{supported_stores_list()}",
            reply_markup=persistent_menu_keyboard(),
        )
        return

    if data in {"copy_link", "share_link"}:
        user_id = update.effective_user.id
        link: Optional[str] = user_last_link.get(user_id)
        if not link:
            await query.message.reply_text(
                text="No link available. Please generate one first.",
            )
            await _send_menu(update, context)
            return
        if data == "copy_link":
            await query.message.reply_text(text=f"Here’s your link again:\n{link}")
        else:
            await query.message.reply_text(text=f"Share this link with friends:\n{link}")
        await _send_menu(update, context)
        return

    if data == "gen_another":
        await query.message.reply_text(
            text="Paste another product link to generate a new cashback link.",
            reply_markup=persistent_menu_keyboard(),
        )
        return


def register_handlers(application) -> None:
    from telegram.ext import CommandHandler, MessageHandler, CallbackQueryHandler, filters

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(on_callback))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))