import pandas as pd
from datetime import datetime

def kelvin_to_celsius(temp_k):
    # Convert Kelvin to Celsius
    return temp_k - 273.15

def transform_weather_data(data):
    # Convert JSON to DataFrame
    forecast_list = data["list"]
    weather_data = []

    for entry in forecast_list:
        dt = datetime.strptime(entry["dt_txt"], "%Y-%m-%d %H:%M:%S")
        temp = kelvin_to_celsius(entry["main"]["temp"])
        feels_like = kelvin_to_celsius(entry["main"]["feels_like"])
        humidity = entry["main"]["humidity"]
        description = entry["weather"][0]["description"]
        wind_speed = entry["wind"]["speed"]
        rain = entry.get("rain", {}).get("3h", 0)

        weather_data.append({
            "DateTime": dt,
            "Temperature (°C)": round(temp, 2),
            "Feels Like (°C)": round(feels_like, 2),
            "Humidity (%)": humidity,
            "Weather": description,
            "Wind Speed (m/s)": wind_speed,
            "Rain (mm)": rain
        })

    df = pd.DataFrame(weather_data)
    df['DateTime'] = pd.to_datetime(df['DateTime'])
    df['Day'] = df['DateTime'].dt.date
    df['Hour'] = df['DateTime'].dt.hour
    return df
