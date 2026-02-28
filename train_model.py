import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib
import random

# Load ETM dataset
df = pd.read_csv("bus_etm_v2.csv")

# -----------------------------
# Calculate live load per bus
# -----------------------------
bus_load = {bus_id: 0 for bus_id in df["Bus_ID"].unique()}
live_loads = []

for idx, row in df.iterrows():
    bus_id = row["Bus_ID"]
    bus_load[bus_id] += 1
    live_loads.append(bus_load[bus_id])

df["Live_ETM_Tickets"] = live_loads

# -----------------------------
# Feature encoding
# -----------------------------
df["Hour"] = df["Boarding_Time"].apply(lambda x: int(x.split(":")[0]))
df["Weather_Enc"] = df["Weather_Condition"].map({"Rainy":1, "Sunny":0, "Overcast":0})

X = df[["Live_ETM_Tickets", "Hour", "Weather_Enc"]]
y = df["Live_ETM_Tickets"]  # Predict next-step load for demo

# Train Random Forest
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

# Save trained model
joblib.dump(model, "model_etm_v2.pkl")
print("Random Forest model trained and saved as model_etm_v2.pkl")