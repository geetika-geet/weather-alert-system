import sqlite3

def generate_alert(city, weather):
    temp = weather["temp"]
    condition = weather["condition"].lower()

    alert_type = None
    severity = None
    condition = condition.lower()
    if temp > 40:
        alert_type = "Heatwave"
        severity = "High"
    elif condition == "rain":
        alert_type = "Rain"
        severity = "Medium"
    elif condition == "storm":
        alert_type = "Storm"
        severity = "High"

    if not alert_type:
        return None

    conn = sqlite3.connect("weather.db")
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO alerts (city, alert_type, severity) VALUES (?, ?, ?)",
        (city, alert_type, severity)
    )

    conn.commit()
    conn.close()
    return alert_type
