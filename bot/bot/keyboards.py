from typing import List
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, KeyboardButton
from .config import ZINGOY_BASE_URL


def persistent_menu_keyboard() -> ReplyKeyboardMarkup:
    buttons: List[List[KeyboardButton]] = [
        [
            KeyboardButton(text="Generate Link"),
            KeyboardButton(text="My Dashboard"),
            KeyboardButton(text="Help"),
        ]
    ]
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True, one_time_keyboard=False)


def start_registration_keyboard() -> InlineKeyboardMarkup:
    buttons = [
        [InlineKeyboardButton(text="Register with Mobile", callback_data="reg_mobile")],
        [InlineKeyboardButton(text="Register with Email", callback_data="reg_email")],
        [InlineKeyboardButton(text="Signup on Zingoy", url=f"{ZINGOY_BASE_URL}")],
    ]
    return InlineKeyboardMarkup(buttons)


def link_actions_keyboard() -> InlineKeyboardMarkup:
    buttons = [
        [InlineKeyboardButton(text="Copy Link", callback_data="copy_link"), InlineKeyboardButton(text="Share", callback_data="share_link")],
        [InlineKeyboardButton(text="Generate Another Link", callback_data="gen_another")],
    ]
    return InlineKeyboardMarkup(buttons)


def unsupported_store_keyboard() -> InlineKeyboardMarkup:
    buttons = [
        [InlineKeyboardButton(text="View Supported Stores", callback_data="view_supported")],
        [InlineKeyboardButton(text="Generate Link", callback_data="gen_link")],
    ]
    return InlineKeyboardMarkup(buttons)