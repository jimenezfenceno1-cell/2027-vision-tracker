import streamlit as st
import pandas as pd
import requests

# 1. Page Configuration
st.set_page_config(page_title="2027 Vision Tracker", page_icon="🎯", layout="centered")

# 2. Gumroad & Admin Access Settings
GUMROAD_PRODUCT_ID = "ATyg84Z7F0AHRCsV73JjCw=="
ADMIN_BYPASS_CODE = "ADMIN2027"

def verify_gumroad_license(license_key: str) -> bool:
    key = license_key.strip()
    if not key:
        return False
    # Check admin bypass first
    if key == ADMIN_BYPASS_CODE:
        return True
    # Verify with Gumroad API
    try:
        response = requests.post(
            "https://gumroad.com",
            data={
                "product_id": GUMROAD_PRODUCT_ID,
                "license_key": key,
            },
            timeout=10,
        )
        result = response.json()
        return result.get("success", False)
    except Exception:
        return False

# 3. Session State for Unlocking
if "unlocked" not in st.session_state:
    st.session_state.unlocked = False

# 4. License Key Gate Screen
if not st.session_state.unlocked:
    st.title("🎯 2027 Vision Tracker")
    st.subheader("Unlock Your Companion App")
    st.write("Enter the license key from your Gumroad receipt to access your tracker.")

    user_key = st.text_input("License Key", type="password", placeholder="XXXXXXXX-XXXXXXXX-XXXXXXXX-XXXXXXXX")

    if st.button("Unlock App", type="primary"):
        if verify_gumroad_license(user_key):
            st.session_state.unlocked = True
            st.rerun()
        else:
            st.error("Invalid license key. Please double-check your Gumroad receipt and try again.")
    st.stop()

# 5. Main Vision Tracker App (Shown after unlock)
st.title("🎯 2027 Vision Tracker")
st.write("Break your 2027 goals into clear, actionable monthly milestones.")

st.divider()

col1, col2 = st.columns(2)
with col1:
    goal_name = st.text_input("2027 Goal Name", value="Emergency Fund / Savings")
    target_amount = st.number_input("Target Goal ($ or Units)", min_value=1, value=10000, step=100)
with col2:
    current_progress = st.number_input("Current Progress", min_value=0, value=1500, step=100)
    months = st.slider("Months to Complete", min_value=1, max_value=12, value=12)

remaining = max(target_amount - current_progress, 0)
monthly_target = remaining / months
percent_complete = min((current_progress / target_amount) * 100, 100.0)

st.subheader("📊 Your Action Plan")
m1, m2, m3 = st.columns(3)
m1.metric("Completion", f"{percent_complete:.1f}%")
m2.metric("Remaining", f"{remaining:,.0f}")
m3.metric("Monthly Target", f"{monthly_target:,.2f} / mo")

st.progress(percent_complete / 100.0)

# Monthly Breakdown Table
schedule = []
running_total = current_progress
for m in range(1, months + 1):
    running_total = min(running_total + monthly_target, target_amount)
    schedule.append({
        "Month": f"Month {m}",
        "Monthly Action": round(monthly_target, 2),
        "Projected Total": round(running_total, 2),
    })

df = pd.DataFrame(schedule)
st.dataframe(df, use_container_width=True, hide_index=True)

