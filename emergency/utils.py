import requests
from django.conf import settings


def get_weather(latitude, longitude):
    try:
        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            'lat': latitude,
            'lon': longitude,
            'appid': settings.OPENWEATHER_API_KEY,
            'units': 'metric',
        }
        response = requests.get(url, params=params, timeout=5)
        data = response.json()
        print("WEATHER API RESPONSE:", data) 
        return {
            'temp': data['main']['temp'],
            'condition': data['weather'][0]['description'],
            'icon': data['weather'][0]['icon'],
        }
    except Exception as e:
        print("WEATHER API ERROR:", e)
        return None