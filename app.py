import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

# --------------------------------
# Page Setup
# --------------------------------

st.set_page_config(
    page_title="Smart Railway Resource Planning System",
    layout="wide"
)

px.defaults.template = "plotly_dark"

# --------------------------------
# Load Data
# --------------------------------

df = pd.read_csv("data/railway_synthetic_dataset.csv")

model = joblib.load("models/demand_model.pkl")
encoder = joblib.load("models/route_encoder.pkl")

df["Date_Time"] = pd.to_datetime(df["Date_Time"])

df["Hour"] = df["Date_Time"].dt.hour
df["Month"] = df["Date_Time"].dt.month
df["DayOfWeek"] = df["Date_Time"].dt.dayofweek

# --------------------------------
# Sidebar Navigation
# --------------------------------

st.sidebar.title("Dashboard")

menu = st.sidebar.radio(
    "",
    [
        "Dashboard",
        "Demand Prediction",
        "Demand Trend", 
        "Monthly Passenger Demand",
        "Delay Analysis"
    ]
)

# --------------------------------
# Filters
# --------------------------------

st.sidebar.subheader("Filters")

route = st.sidebar.selectbox(
    "Route",
    df["Route"].unique()
)

month = st.sidebar.selectbox(
    "Month",
    sorted(df["Month"].unique())
)

day = st.sidebar.selectbox(
    "Day of Week",
    sorted(df["DayOfWeek"].unique())
)

filtered_df = df[
    (df["Route"] == route) &
    (df["Month"] == month) &
    (df["DayOfWeek"] == day)
]

# --------------------------------
# Dashboard Overview
# --------------------------------

if menu == "Dashboard":

    st.title("🚆 Smart Railway Resource Planning System")

    # -----------------------------
    # Metrics
    # -----------------------------

    col1,col2,col3,col4 = st.columns(4)

    col1.metric("🚆 Total Passengers", int(df["Passenger_Count"].sum()))
    col2.metric("🚉 Active Trains", df["Train_ID"].nunique())
    col3.metric("📊 Avg Passengers", int(df["Passenger_Count"].mean()))
    col4.metric("⏱ Avg Delay", round(df["Delay_Minutes"].mean(),1))

    st.divider()

   

    # -----------------------------
    # Top Routes by Passenger Count
    # -----------------------------

    st.subheader("Top Routes by Passenger Demand")

    route_demand = df.groupby("Route")["Passenger_Count"].sum().reset_index()

    fig2 = px.bar(
        route_demand,
        x="Route",
        y="Passenger_Count",
        color="Passenger_Count",
        color_continuous_scale="Viridis"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # -----------------------------
    # Platform Usage Overview
    # -----------------------------

    st.subheader("Platform Usage Overview")

    fig3 = px.histogram(
        df,
        x="Platform_Number",
        color="Platform_Number",
        color_discrete_sequence=px.colors.qualitative.Bold
    )

    st.plotly_chart(fig3, use_container_width=True)

# --------------------------------
# Demand Prediction
# --------------------------------

elif menu == "Demand Prediction":

    st.header("Passenger Demand Prediction")

    coaches = st.slider("Number of Coaches",8,18,10)
    holiday = st.selectbox("Holiday",[0,1])

    if st.button("Predict Demand"):

        route_encoded = encoder.transform([route])[0]

        prediction = model.predict(
            [[route_encoded,coaches,3,holiday,12,month]]
        )[0]

        st.success(f"Predicted Passenger Demand: {int(prediction)}")

        capacity = coaches * 72

        if prediction > capacity:

            extra = int((prediction-capacity)/72)+1

            st.warning(f"Add {extra} extra coaches")

        else:

            st.success("Current coaches sufficient")

# --------------------------------
# Demand Trend
# --------------------------------

elif menu == "Demand Trend":

    st.header("📈 Passenger Demand Trend")

    trend = filtered_df.groupby("DayOfWeek")["Passenger_Count"].mean().reset_index()

    fig = px.bar(
        trend,
        x="DayOfWeek",
        y="Passenger_Count",
        color="Passenger_Count",
        color_continuous_scale="Plasma",
        title="Average Passenger Demand by Day of Week"
    )

    st.plotly_chart(fig, use_container_width=True)



# --------------------------------
# Monthly Passenger Demand
# --------------------------------
elif menu == "Monthly Passenger Demand":

    st.header("📅 Monthly Passenger Demand")

    route_df = df[df["Route"] == route]

    if route_df.empty:
        st.warning("No data available for this route")
    else:

        monthly = route_df.groupby("Month")["Passenger_Count"].sum().reset_index()

        fig = px.line(
            monthly,
            x="Month",
            y="Passenger_Count",
            markers=True,
            title=f"Monthly Passenger Demand for {route}"
        )

        fig.update_traces(
            line=dict(color="cyan", width=4)
        )

        st.plotly_chart(fig, use_container_width=True)

        peak_month = monthly.loc[monthly["Passenger_Count"].idxmax()]

        st.success(
            f"Peak travel month: {int(peak_month['Month'])} "
            f"with {int(peak_month['Passenger_Count'])} passengers"
        )


# --------------------------------
# Delay Analysis
# --------------------------------

elif menu == "Delay Analysis":

    st.header("⏱ Delay vs Passenger Demand")

    fig = px.scatter(
        filtered_df,
        x="Delay_Minutes",
        y="Passenger_Count",
        size="Passenger_Count",
        color="Passenger_Count",
        color_continuous_scale="Rainbow"
    )

    st.plotly_chart(fig, use_container_width=True)
