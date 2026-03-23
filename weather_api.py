import requests
import os
from dotenv import load_dotenv

load_dotenv()

class WeatherAPI:
    def __init__(self):
        self.api_key = os.getenv("OPENWEATHER_API_KEY")
        self.url = "http://api.openweathermap.org/data/2.5/weather"

    def get_weather(self, city):
        params = {'q': city, 'appid': self.api_key, 'units': 'metric'}
        response = requests.get(self.url, params=params)
        
        if response.status_code == 200:
            return response.json()
        return None