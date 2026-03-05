# 🚆 Smart Railway Resource Planning System

## 📌 Overview

The **Smart Railway Resource Planning System** is a data-driven dashboard designed to assist railway planners in making better operational decisions.
The system analyzes railway operational data and predicts passenger demand to help optimize resource allocation.

The goal of this project is to:

* Reduce overcrowding
* Improve passenger experience
* Optimize railway resources such as trains, coaches, and platforms
* Enable data-driven planning during peak travel periods

The application provides an **interactive web dashboard** built with **Streamlit**, combined with **machine learning models** and **data visualizations**.

---

# 🎯 Objectives

This project focuses on solving common railway planning challenges:

• Predict passenger demand
• Identify high-traffic routes
• Detect peak travel periods
• Analyze platform congestion
• Monitor delay patterns
• Recommend resource allocation (e.g., additional coaches)

---

# 🛠️ Technologies Used

### Programming Language

* Python

### Libraries

* Streamlit (dashboard development)
* Pandas (data processing)
* Plotly (interactive visualizations)
* Scikit-learn (machine learning model)
* Joblib (model saving/loading)

### Tools

* Git & GitHub
* Jupyter Notebook
* VS Code / Python IDE

---

# 📊 Dataset

A **synthetic dataset** is used to simulate railway operations data.

### Dataset Fields

| Column            | Description                       |
| ----------------- | --------------------------------- |
| Train_ID          | Unique identifier for train       |
| Route             | Source–Destination route          |
| Date_Time         | Date and time of train operation  |
| Passenger_Count   | Number of passengers traveling    |
| Number_of_Coaches | Total coaches in train            |
| Platform_Number   | Platform assigned to train        |
| Delay_Minutes     | Delay duration                    |
| Holiday           | Indicates if the day is a holiday |

Additional extracted features:

* Month
* Hour
* DayOfWeek

These features help analyze **seasonal travel patterns** and **peak demand periods**.

---

# 📁 Project Structure

```
smart-railway-planner
│
├── data
│   └── railway_synthetic_dataset.csv
│
├── models
│   ├── demand_model.pkl
│   └── route_encoder.pkl
│
├── train_model.py
├── app.py
├── requirements.txt
└── README.md
```

### File Description

**train_model.py**

* Trains the machine learning model for passenger demand prediction.

**app.py**

* Main Streamlit dashboard application.

**railway_synthetic_dataset.csv**

* Synthetic railway operations dataset.

**demand_model.pkl**

* Trained machine learning model.

**route_encoder.pkl**

* Encodes route names into numerical format.

---

# 🤖 Machine Learning Model

A regression model is used to predict **expected passenger demand** based on:

* Route
* Month
* Holiday indicator
* Number of coaches
* Day of week

The model helps railway planners estimate passenger load and make proactive resource decisions.

---

# 📈 Dashboard Features

The interactive dashboard contains several analytics modules.

## 1️⃣ Dashboard Overview

Displays key system metrics:

* Total passengers
* Active trains
* Average passengers per train
* Average delay

Includes visualizations such as:

* Top routes by passenger traffic
* Platform usage overview

---

## 2️⃣ Demand Prediction

Predicts expected passenger demand using the trained ML model.

Inputs:

* Route
* Month
* Holiday indicator
* Number of coaches

Outputs:

* Predicted passenger demand
* Recommendation for additional coaches if overcrowding risk is detected

---

## 3️⃣ Demand Trend Analysis

Shows passenger demand patterns based on **day of week**.

This helps planners understand:

* Weekend travel spikes
* Weekday commuter traffic

---

## 5️⃣ Monthly Passenger Demand

Analyzes seasonal passenger demand across months.

Helps detect:

* Peak travel months
* Seasonal travel patterns

Example insight:

> "December shows the highest passenger demand due to holiday travel."

---

## 7️⃣ Delay Analysis

Examines the relationship between passenger demand and train delays.

Helps identify:

* High-demand trains causing delays
* Routes requiring operational adjustments

---

# 🚀 How to Run the Project

## 1️⃣ Clone the Repository

```
git clone https://github.com/yourusername/smart-railway-planner.git
cd smart-railway-planner
```

---

## 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

## 3️⃣ Train the Model

```
python train_model.py
```

This generates the trained models inside the `models` folder.

---

## 4️⃣ Run the Dashboard

```
streamlit run app.py
```

The dashboard will open in your browser.

---

# 💡 Example Use Cases

Railway authorities can use this system to:

• Predict passenger demand
• Plan train schedules efficiently
• Allocate coaches dynamically
• Reduce platform congestion
• Identify peak travel seasons

---

# 🌟 Future Improvements

Potential enhancements for this system include:

* Integration with real railway datasets
* Real-time demand prediction
* Deep learning forecasting models
* Passenger ticket booking data integration
* AI-based train scheduling optimization
* Route-wise demand heatmaps

---

# 👩‍💻 Author

**Sreeja Reddy**
B.Tech CSE (AI & ML)
CVR College of Engineering

GitHub: https://github.com/sreejareddy-24

---

# 📜 License

This project is intended for educational and research purposes.
