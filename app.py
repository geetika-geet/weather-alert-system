from flask import Flask, request, jsonify
from apscheduler.schedulers.background import BackgroundScheduler
import sqlite3

from database import init_db
from weather_service import fetch_weather
from alert_service import generate_alert

app = Flask(__name__)
init_db()

def check_weather_job():
    conn = sqlite3.connect("weather.db")
    cur = conn.cursor()
    cur.execute("SELECT DISTINCT city FROM users")
    cities = [row[0] for row in cur.fetchall()]
    conn.close()

    for city in cities:
        weather = fetch_weather(city)
        generate_alert(city, weather)

scheduler = BackgroundScheduler()
scheduler.add_job(check_weather_job, "interval", minutes=15)
scheduler.start()

@app.route("/")
def home():
    return "Weather Alert System Running"

@app.route("/register", methods=["POST"])
def register():
    data = request.json
    conn = sqlite3.connect("weather.db")
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (name, city) VALUES (?, ?)",
        (data["name"], data["city"])
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "User registered successfully"})

@app.route("/alerts", methods=["GET"])
def alerts():
    conn = sqlite3.connect("weather.db")
    cur = conn.cursor()
    cur.execute("SELECT city, alert_type, severity, created_at FROM alerts")
    data = cur.fetchall()
    conn.close()
    return jsonify(data)

@app.route("/force-alert")
def force_alert():
    conn = sqlite3.connect("weather.db")
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO alerts (city, alert_type, severity) VALUES (?, ?, ?)",
        ("Delhi", "Heatwave", "High")
    )
    conn.commit()
    conn.close()
    return "FORCE ALERT INSERTED"

if __name__ == "__main__":
    app.run(debug=True)
