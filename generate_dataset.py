import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# -----------------------------
# Configuration
# -----------------------------

num_rows = 4000

routes = [
    "Hyderabad-Delhi",
    "Hyderabad-Mumbai",
    "Hyderabad-Chennai",
    "Hyderabad-Bangalore",
    "Delhi-Mumbai",
    "Chennai-Bangalore",
    "Mumbai-Chennai",
    "Delhi-Kolkata",
    "Kolkata-Hyderabad"
]

start_date = datetime(2025,1,1)

data = []

# -----------------------------
# Generate synthetic records
# -----------------------------

for i in range(num_rows):

    train_id = random.randint(12000,12999)

    route = random.choice(routes)

    date = start_date + timedelta(days=random.randint(0,365))

    hour = random.randint(0,23)
    minute = random.choice([0,15,30,45])

    dt = datetime(date.year,date.month,date.day,hour,minute)

    coaches = random.randint(8,18)

    capacity = coaches * 72

    weekend = 1 if dt.weekday() >= 5 else 0

    base_demand = random.randint(int(capacity*0.6), int(capacity*1.2))

    if weekend:
        base_demand += random.randint(50,150)

    passenger_count = max(50, base_demand)

    platform = random.randint(1,10)

    delay = max(0, int(np.random.normal(5,6)))

    data.append([
        train_id,
        route,
        dt.strftime("%Y-%m-%d %H:%M"),
        passenger_count,
        coaches,
        platform,
        delay,
        weekend
    ])

# -----------------------------
# Create dataframe
# -----------------------------

df = pd.DataFrame(data, columns=[
    "Train_ID",
    "Route",
    "Date_Time",
    "Passenger_Count",
    "Number_of_Coaches",
    "Platform_Number",
    "Delay_Minutes",
    "Weekend"
])

# -----------------------------
# Save dataset
# -----------------------------

df.to_csv("data/railway_synthetic_dataset.csv", index=False)

print("Dataset created successfully!")
print("Rows:", len(df))