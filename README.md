# Weather ETL Pipeline – Budapest Forecast
This project is a Python-based ETL pipeline that extracts hourly weather forecast data from the OpenWeather API, transforms and cleans the data, stores it in a PostgreSQL database, and visualizes temperature trends using a heatmap. The pipeline is designed for Budapest, but can be easily adapted to other cities.

## Project Overview
**Extract**: Fetches 5-day hourly forecast data from OpenWeather API.

**Transform**: Converts raw JSON into a structured pandas DataFrame, including temperature conversion from Kelvin to Celsius and time breakdown into day and hour.

**Load**: Saves the cleaned data into a PostgreSQL database using SQLAlchemy.

**Visualize**: Generates a heatmap showing hourly temperature trends per day using Seaborn and Matplotlib.

## Project Structure

weather_etl/  
├── main.py               *# Main script to run the ETL pipeline*  
├── extract.py            *# API data extraction logic*  
├── transform.py          *# Data cleaning and transformation*  
├── load.py               *# Database saving logic*  
├── .env                  *# Environment variables (API key, DB credentials)*  
├── requirements.txt      *# Python dependencies*  
└── README.md             *# Project documentation*

## How to Run the Project
1. Clone the Repository  
git clone https://github.com/szabina-t96/weather-etl.git  
cd weather-etl  


2. Set Up Environment Variables  
Create a .env file in the project root with the following content:

    OPENWEATHER_API_KEY=your_openweather_api_key  

    DB_USERNAME=your_db_username  

    DB_PASSWORD=your_db_password  

    DB_HOST=localhost  

    DB_PORT=5432  

    DB_NAME=weather_db  


3. Create a Virtual Environment and Install Dependencies  
python -m venv venv  
source venv/bin/activate  *# On Windows: venv\Scripts\activate*  
pip install -r requirements.txt


4. Ensure PostgreSQL Is Running  
Make sure your PostgreSQL server is running and the database specified in .env exists. You can create it manually or via a script.


5. Run the ETL Pipeline  
main.py

   This will: Fetch weather data for Budapest, Transform and clean the data, Save it to the PostgreSQL database, Display a heatmap of hourly temperatures by day

## Visualization
The pipeline generates a heatmap showing hourly temperature forecasts for each day. This helps identify daily patterns and temperature fluctuations throughout the forecast period.

## Technologies Used
Python 3.10+  
requests – for API calls  
pandas – for data manipulation  
sqlalchemy – for database connection  
psycopg2-binary – PostgreSQL driver  
matplotlib & seaborn – for data visualization  
python-dotenv – for managing environment variables

## Requirements
requests  
pandas  
sqlalchemy  
psycopg2-binary  
matplotlib  
seaborn  
python-dotenv

## Customization
To change the target city, modify the city variable in main.py:
city = "Budapest"
You can replace "Budapest" with any city supported by the OpenWeather API.

## Notes
The pipeline currently uses the OpenWeather free tier, which may have limitations on request frequency and data granularity.

The PostgreSQL table will be replaced each time the script runs (if_exists='replace'), but this can be modified to append or update data as needed.