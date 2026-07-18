import streamlit as st
import pandas as pd
import folium

from folium.plugins import HeatMap
from streamlit_folium import st_folium

# Load processed fire data
df = pd.read_csv("data/fires_processed.csv")

# Page title
st.title("🔥 Forest Fire Intelligence Dashboard")

# =====================
# Statistics
# =====================

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Fires", len(df))

col2.metric(
    "High Risk",
    len(df[df["risk_level"] == "HIGH"])
)

col3.metric(
    "Medium Risk",
    len(df[df["risk_level"] == "MEDIUM"])
)

col4.metric(
    "Low Risk",
    len(df[df["risk_level"] == "LOW"])
)

# =====================
# Filters
# =====================

selected = st.sidebar.selectbox(
    "Risk Level",
    ["ALL", "HIGH", "MEDIUM", "LOW"]
)

if selected != "ALL":
    df = df[df["risk_level"] == selected]

# =====================
# Map
# =====================

m = folium.Map(
    location=[20.5937, 78.9629],
    zoom_start=5
)

for _, row in df.iterrows():

    if row["risk_level"] == "HIGH":
        color = "red"

    elif row["risk_level"] == "MEDIUM":
        color = "orange"

    else:
        color = "green"

    folium.CircleMarker(
        location=[
            row["latitude"],
            row["longitude"]
        ],
        radius=8,
        color=color,
        fill=True,
        fill_color=color,
        popup=(
            f"Risk: {row['risk_level']}<br>"
            f"Score: {row['risk_score']}<br>"
            f"FRP: {row['frp']}"
        )
    ).add_to(m)

# Heatmap Layer
heat_data = [
    [
        row["latitude"],
        row["longitude"],
        row["risk_score"]
    ]
    for _, row in df.iterrows()
]

HeatMap(heat_data).add_to(m)

st_folium(m, width=1200, height=600)

# =====================
# Table
# =====================

st.subheader("Fire Detection Data")

st.dataframe(df)