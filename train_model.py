import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import joblib

# Load dataset
df = pd.read_csv("data/railway_synthetic_dataset.csv")

# Convert Date_Time
df["Date_Time"] = pd.to_datetime(df["Date_Time"])

# Create time features
df["Hour"] = df["Date_Time"].dt.hour
df["Month"] = df["Date_Time"].dt.month

# Encode Route
encoder = LabelEncoder()
df["Route_encoded"] = encoder.fit_transform(df["Route"])

# Features
X = df[[
"Route_encoded",
"Number_of_Coaches",
"Platform_Number",
"Weekend",
"Hour",
"Month"
]]

# Target
y = df["Passenger_Count"]

# Train test split
X_train, X_test, y_train, y_test = train_test_split(
X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestRegressor()
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "models/demand_model.pkl")
joblib.dump(encoder, "models/route_encoder.pkl")

print("Model trained and saved successfully!")