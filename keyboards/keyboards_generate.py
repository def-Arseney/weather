from aiogram import Router
from aiogram.types import KeyboardButton,ReplyKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder
def generate_geo():
    kb_builder = ReplyKeyboardBuilder()
    geo_btn = KeyboardButton(
        text="Отправить геолокацию",
        request_location=True
    )
    kb_builder.row(geo_btn)

    keyboard: ReplyKeyboardMarkup = kb_builder.as_markup(
        resize_keyboard=True
    )
    return keyboard