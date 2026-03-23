# 🌤️ Weather Dashboard CLI

A comprehensive Python-based command-line interface (CLI) that provides real-time weather data and 5-day forecasts using the OpenWeatherMap API. 

## ✨ Features
* **Current Weather:** Real-time temperature, humidity, and wind speed.
* **5-Day Forecast:** Daily weather summaries with high/low temperatures.
* **Smart Caching:** Reduces API calls by storing data locally for 10 minutes.
* **Unit Toggle:** Easily switch between Celsius and Fahrenheit.
* **Error Handling:** Gracefully handles invalid city names and network issues.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **API:** [OpenWeatherMap](https://openweathermap.org/api)
* **Libraries:** `requests`, `python-dotenv`

## 📂 Project Structure
```text
week6-weather-dashboard/
│── weather_app/
│   ├── weather_api.py       # Handles API requests and caching
│   ├── weather_parser.py    # Cleans and formats raw JSON data
│   ├── weather_display.py   # Renders the ASCII dashboard
│   └── main.py              # Application entry point
│── data/
│   └── cache/               # Temporary storage for API responses
│── .env                     # Private API Keys (Hidden)
└── requirements.txt         # Project dependencies
