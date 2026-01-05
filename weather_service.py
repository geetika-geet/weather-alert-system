import requests
import sqlite3
from datetime import datetime, timedelta

API_KEY = "efebbd6a927306ee60a8194e1787a584"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
CACHE_TIME = 10

def fetch_weather(city):
    conn = sqlite3.connect("weather.db")
    cur = conn.cursor()

    cur.execute("""
    SELECT temperature, condition, timestamp
    FROM weather_data
    WHERE city = ?
    ORDER BY timestamp DESC
    LIMIT 1
    """, (city,))
    row = cur.fetchone()

    if row:
        last_time = datetime.fromisoformat(row[2])
        if datetime.now() - last_time < timedelta(minutes=CACHE_TIME):
            conn.close()
            return {"temp": row[0], "condition": row[1]}

    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(BASE_URL, params=params).json()

    temp = response["main"]["temp"]
    condition = response["weather"][0]["main"]

    cur.execute(
        "INSERT INTO weather_data (city, temperature, condition) VALUES (?, ?, ?)",
        (city, temp, condition)
    )

    conn.commit()
    conn.close()
    return {"temp": temp, "condition": condition}
