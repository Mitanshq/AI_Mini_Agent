import requests
from config import WEATHER_API_KEY

def get_weather(city: str):
    try:
        url = "https://api.openweathermap.org/data/2.5/weather"
    
        params = {
            'q': city,
            'appid': WEATHER_API_KEY,
            'units': 'metric'
        }
        
        response = requests.get(
            url, 
            params,
            timeout=10
        )
        response.raise_for_status()
        
        data = response.json()
        
        return {
            'city': data['name'],
            "temperature": data['main']['temp'],
            "condition": data["weather"][0]["main"],
            "description": data["weather"][0]["description"],
            "humidity": data["main"]["humidity"]
        }
        
    except requests.exceptions.HTTPError:
        return {
            "error": f"Couldn't find city: {city}"
        }
        
    except Exception as e:
        return {
            'Error': str(e)
        }
        
