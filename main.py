from weather_api import WeatherAPI
from weather_parser import WeatherParser
from weather_display import WeatherDisplay

def start_app():
    api = WeatherAPI()
    parser = WeatherParser()
    ui = WeatherDisplay()

    city = input("Enter a city: ")
    raw_data = api.get_weather(city)

    if raw_data:
        clean_data = parser.simplify(raw_data)
        ui.show(clean_data)
    else:
        print("❌ City not found!")

if __name__ == "__main__":
    start_app()