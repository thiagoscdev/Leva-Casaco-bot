import os
from dotenv import load_dotenv

load_dotenv(override=True)

tele_key = os.getenv('telegram_bot_key')
open_weather_key = os.getenv('open_weather_key')
