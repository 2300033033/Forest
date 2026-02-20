import streamlit as st
from utils.alert import get_alerts

st.title("🌲 Forest Office Alert Dashboard")

alerts = get_alerts()

if not alerts:
    st.success("No Active Fire Alerts 🔥")
else:
    st.error("🚨 Active Fire Alerts Detected!")

    for alert in reversed(alerts):
        with st.container():
            st.subheader(f"🔥 {alert['risk']} Alert")
            st.write(f"📍 Location: {alert['location']}")
            st.write(f"🕒 Time: {alert['time']}")
            st.write(f"🖼 Image: {alert['image']}")
            st.write(f"📌 Status: {alert['status']}")
            st.divider()