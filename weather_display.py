class WeatherDisplay:
    @staticmethod
    def show(data):
        print("\n--- 🌤️  WEATHER REPORT ---")
        print(f"City:      {data['name']}")
        print(f"Temp:      {data['temp']}°C")
        print(f"Condition: {data['desc']}")
        print(f"Humidity:  {data['humidity']}%")
        print("------------------------")