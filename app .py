import streamlit as st
import pandas as pd

st.set_page_config(page_title="2027 Vision & Goal Tracker", layout="centered")
st.title("2027 Vision Board & Goal Action Tracker")
st.write("Break your 2027 vision into measurable monthly milestones.")

goal_name = st.text_input("Primary 2027 Goal (e.g., Save $25,000, Launch Side Business)", "Save $25,000")
target_amount = st.number_input("Target Number / Milestone", min_value=1, value=25000)
current_progress = st.number_input("Current Starting Point", min_value=0, value=2500)
months = st.slider("Months to Complete", 1, 12, 12)

remaining = max(0, target_amount - current_progress)
monthly_target = remaining / months
percent_done = min(100.0, (current_progress / target_amount) * 100)

st.subheader("Your 2027 Action Breakdown")
col1, col2 = st.columns(2)
col1.metric("Completion Progress", f"{percent_done:.1f}%")
col2.metric("Monthly Target Needed", f"{monthly_target:,.2f} / mo")

st.progress(percent_done / 100)

schedule = pd.DataFrame({
    "Month": [f"Month {i}" for i in range(1, months + 1)],
    "Projected Cumulative Total": [round(current_progress + (monthly_target * i), 2) for i in range(1, months + 1)]
})
st.dataframe(schedule, use_container_width=True)
