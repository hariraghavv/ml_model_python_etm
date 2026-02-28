import pandas as pd
import random
from datetime import datetime, timedelta

# -----------------------------
# Generate ETM-style mock data
# -----------------------------
num_buses = 20
routes = ["Metro_1", "Express_2", "Local_3", "Rapid_4", "Circular_5"]
stops = {
    "Metro_1": ["Stop A", "Stop B", "Stop C"],
    "Express_2": ["Stop D", "Stop E", "Stop F"],
    "Local_3": ["Stop G", "Stop H", "Stop I"],
    "Rapid_4": ["Stop J", "Stop K", "Stop L"],
    "Circular_5": ["Stop M", "Stop N", "Stop O"]
}
fare_types = ["Adult", "Student", "Senior"]
weather_options = ["Rainy", "Sunny", "Overcast"]

data = []
ticket_id = 1001
start_time = datetime.strptime("06:00:00", "%H:%M:%S")

for _ in range(1000):  # 1000+ ETM tickets
    route = random.choice(routes)
    bus_id = random.randint(1, num_buses)
    boarding_stop = random.choice(stops[route][:-1])
    destination_stop = stops[route][-1]
    boarding_time = (start_time + timedelta(minutes=random.randint(0,960))).strftime("%H:%M:%S")
    fare = random.choice(fare_types)
    weather = random.choice(weather_options)
    
    data.append([
        ticket_id, bus_id, route, boarding_stop, destination_stop,
        boarding_time, fare, weather
    ])
    ticket_id += 1

df = pd.DataFrame(data, columns=[
    "Ticket_ID", "Bus_ID", "Route", "Boarding_Stop", 
    "Destination_Stop", "Boarding_Time", "Fare_Type", "Weather_Condition"
])

# Save CSV
df.to_csv("bus_etm_v2.csv", index=False)
print("bus_etm_v2.csv created with 1000+ ETM records!")