from flask import Flask, jsonify, request
from flask_cors import CORS
import random
from datetime import datetime

app = Flask(__name__)
CORS(app)

sensor_records = []

@app.route("/")
def home():
    return "Smart Agriculture Backend Running"

@app.route("/api/sensor-data", methods=["GET"])
def get_sensor_data():
    data = {
        "temperature": random.randint(20, 38),
        "humidity": random.randint(40, 90),
        "soil_moisture": random.randint(10, 80),
        "time": datetime.now().strftime("%H:%M:%S")
    }

    if data["soil_moisture"] < 30:
        data["irrigation"] = "ON"
        data["alert"] = "Soil moisture is low. Irrigation needed."
    else:
        data["irrigation"] = "OFF"
        data["alert"] = "Soil moisture is normal."

    sensor_records.append(data)
    return jsonify(data)

@app.route("/api/history", methods=["GET"])
def history():
    return jsonify(sensor_records)

if __name__ == "__main__":
    app.run(debug=True)