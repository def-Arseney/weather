from aiogram import Router
import requests
key = "0159ac1eeafd35b53fa67b44cbd67bda"
def get_wether(lat, lon):
    url = f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&units=metric&appid={key}'
    weather_data = requests.get(url).json()
    tem = weather_data["main"]["temp"]
    description = weather_data["weather"][0]["description"]
    return tem, description