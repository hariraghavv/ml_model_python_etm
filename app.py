# app.py
from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd
import joblib
import random

app = Flask(__name__)
CORS(app)  # Proper CORS enablement

# -----------------------------
# Load trained Random Forest model and ETM dataset
# -----------------------------
model = joblib.load("model_etm.pkl")
df = pd.read_csv("bus_etm_v2.csv")

# -----------------------------
# Safety-first: Handle column mismatches
# -----------------------------
time_col = "Timestamp" if "Timestamp" in df.columns else "Boarding_Time"
weather_col = "Weather_Condition" if "Weather_Condition" in df.columns else "Weather"
dest_col = "Destination_Stop_ID" if "Destination_Stop_ID" in df.columns else "Destination_Stop"

# Extract hour and encode weather
df["Hour"] = df[time_col].apply(lambda x: int(str(x).split(":")[0]))
df["Weather_Enc"] = df[weather_col].map({"Rainy": 1, "Rain": 1, "Sunny": 0, "Overcast": 0}).fillna(0)

# -----------------------------
# Calculate live load (active tickets per bus)
# -----------------------------
bus_load = {bus_id: 0 for bus_id in df["Bus_ID"].unique()}
live_loads = []
for idx, row in df.iterrows():
    bus_id = row["Bus_ID"]
    bus_load[bus_id] += 1
    live_loads.append(bus_load[bus_id])
df["Live_Load"] = live_loads

# Define high-demand stops for volatility demo
high_demand_stops = ["Stop B", "Stop D"]  # Example: School or Office stops

def predict_ai(row):
    features = [[row["Live_Load"], row["Hour"], row["Weather_Enc"]]]
    base_pred = int(model.predict(features)[0])
    # Stop-specific surge for demo
    surge_offset = 0
    if row[dest_col] in high_demand_stops:
        surge_offset = random.randint(5, 15)  # Simulate passenger spike
    return base_pred + surge_offset

# Apply AI predictions
df["AI_Predicted"] = df.apply(predict_ai, axis=1)

# -----------------------------
# Flask API endpoint
# -----------------------------
@app.route("/api/buses", methods=["GET"])
def get_buses():
    buses_json = []
    for idx, row in df.iterrows():
        predicted = row["AI_Predicted"]

        # Determine status
        if predicted > 85:
            status = "ETM Critical"
        elif predicted > 50:
            status = "Stable"
        else:
            status = "Optimized"

        buses_json.append({
            "id": int(row["Bus_ID"]),
            "routeName": f"Bus {row['Bus_ID']} {row['Route_ID']} (ETM-Sync)",
            "currentOccupancy": int(row["Live_Load"]),
            "predictedOccupancy": predicted,
            "status": status,
            "routePath": row["Route_ID"]
        })

    return jsonify(buses_json)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)