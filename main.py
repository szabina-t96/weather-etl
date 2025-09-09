import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from dotenv import load_dotenv

from extract import fetch_weather_data
from transform import transform_weather_data
from load import save_to_database

def plot_temperature_heatmap(df, city):
    # Creating a heatmap with daily and hourly breakdown
    df_pivot = df.pivot(index='Day', columns='Hour', values='Temperature (°C)')
    average_value = df['Temperature (°C)'].mean()

    sns.set(style="whitegrid")
    plt.figure(figsize=(14, 8))
    sns.heatmap(df_pivot, annot=True, fmt=".1f", cmap="coolwarm", linewidths=0.5, cbar_kws={'label': 'Temperature (°C)'})
    plt.title(f"Hourly Temperature Forecast by Day – {city}", fontsize=16)
    plt.xlabel("Hour of Day")
    plt.ylabel("Date")
    plt.axhline(y=0, color='gray', linestyle='--', label=f'Average Temp: {round(average_value, 2)}°C')
    plt.legend(loc='upper right')
    plt.tight_layout()
    plt.show()

def main():
    load_dotenv()
    api_key = os.getenv("OPENWEATHER_API_KEY")
    city = "Budapest"

    print("Getting data...")
    raw_data = fetch_weather_data(api_key, city)

    print("Converting data...")
    df = transform_weather_data(raw_data)
    print(df.head())

    print("Creating a chart...")
    plot_temperature_heatmap(df, city)

    print("Saving data to database...")
    save_to_database(df, table_name='weather_data')

    print("ETL process finished successfully.")

if __name__ == "__main__":
    main()
