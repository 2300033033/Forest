import json
import os
from datetime import datetime

ALERT_FILE = "alerts.json"

def save_alert(risk, location, image_name):
    alert_data = {
        "risk": risk,
        "location": location,
        "image": image_name,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": "Sent to Forest Office (Demo)"
    }

    if os.path.exists(ALERT_FILE):
        with open(ALERT_FILE, "r") as f:
            alerts = json.load(f)
    else:
        alerts = []

    alerts.append(alert_data)

    with open(ALERT_FILE, "w") as f:
        json.dump(alerts, f, indent=4)