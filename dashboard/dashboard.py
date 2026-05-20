import streamlit as st
from streamlit_autorefresh import st_autorefresh
from utils.shared_data import latest_data
import pandas as pd
from datetime import datetime

# Auto refresh every 2 seconds
st_autorefresh(interval=2000, key="factorydashboard")

st.set_page_config(
    page_title="Industrial AI System",
    layout="wide"
)

st.title("🏭 Multi-Agent Industrial Automation System")

# MACHINE INFO
st.subheader("📡 Live Machine Monitoring")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "🌡 Temperature",
        f"{latest_data['temperature']} °C"
    )

with col2:
    st.metric(
        "📈 Vibration",
        latest_data['vibration']
    )

with col3:
    st.metric(
        "⚡ Current",
        f"{latest_data['current']} A"
    )

# STATUS
st.subheader("🟢 Machine Status")

st.write(f"Machine ID: {latest_data['machine_id']}")
st.write(f"Status: {latest_data['status']}")

# ALERTS
st.subheader("🚨 AI Fault Alerts")

for alert in latest_data["alerts"]:
    if "HEALTHY" in alert:
        st.success(alert)
    else:
        st.error(alert)