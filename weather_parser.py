class WeatherParser:
    @staticmethod
    def simplify(data):
        return {
            "name": data['name'],
            "temp": round(data['main']['temp']),
            "desc": data['weather'][0]['description'].capitalize(),
            "humidity": data['main']['humidity']
        }