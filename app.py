import streamlit as st
from calculator import calculate_footprint

st.set_page_config(page_title="EcoMeter", page_icon="🌍")
st.title("🌍 EcoMeter – Carbon Footprint Calculator")

st.write("Estimate your weekly carbon emissions and get eco-friendly tips!")

transport = st.number_input("🚗 Kilometers traveled (per week):", 0)
electricity = st.number_input("⚡ Electricity used (kWh per week):", 0)
meals = st.number_input("🥗 Vegetarian meals per week", min_value=0)

if st.button("Calculate Footprint"):
    total = calculate_footprint(transport, electricity, meat)
    st.success(f"Your estimated weekly CO₂ footprint: **{total} kg**")

    if total < 50:
        st.info("✅ Excellent! You're very eco-friendly 🌱")
    elif total < 100:
        st.warning("⚠️ Moderate footprint — try reducing electricity usage.")
    else:
        st.error("🚨 High footprint! Consider using public transport or renewable energy.")
