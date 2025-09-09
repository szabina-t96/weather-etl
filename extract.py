import requests

def fetch_weather_data(api_key, city):
    # Get weather data from OpenWeather API-ból
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&cnt=240&appid={api_key}"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"API error: {response.status_code}")