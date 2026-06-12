from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from keyboards.keyboards_generate import generate_geo
from api.api_service import get_wether
ro = Router()

@ro.message(Command("start"))
async def start(message:Message):
    await message.answer("Этот бот показывает погоду по вашему месту",reply_markup = generate_geo())

@ro.message(F.location)
async def process_location(message: Message):
    lat = message.location.latitude
    lon = message.location.longitude
    tem,description = get_wether(lat, lon)
    await message.answer(text=f'Ваши координаты: {lat, lon}\nТемпература: {tem}\nПогода: {description}')