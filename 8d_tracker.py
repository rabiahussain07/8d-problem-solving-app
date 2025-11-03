import streamlit as st

st.title("🧠 8D Problem Solving Tracker")

# Initialize session state
if "8d_data" not in st.session_state:
    st.session_state["8d_data"] = {}

# Define 8D steps
steps = {
    "D1": "Team Formation",
    "D2": "Problem Description",
    "D3": "Containment Actions",
    "D4": "Root Cause Analysis",
    "D5": "Permanent Corrective Actions",
    "D6": "Implement & Validate",
    "D7": "Prevent Recurrence",
    "D8": "Congratulate Team"
}

# Input form
with st.form("8D Form"):
    selected_step = st.selectbox("Select 8D Step", list(steps.keys()))
    description = st.text_area(f"{steps[selected_step]} Details")
    submitted = st.form_submit_button("Save Step")
    if submitted:
        st.session_state["8d_data"][selected_step] = description
        st.success(f"{steps[selected_step]} saved!")

# Display saved steps
st.subheader("📋 Current 8D Report")
for step, label in steps.items():
    if step in st.session_state["8d_data"]:
        st.markdown(f"**{label}**: {st.session_state['8d_data'][step]}")
    else:
        st.markdown(f"**{label}**: _Not yet entered_")

import pandas as pd
import io

# Convert 8D data to DataFrame
steps = {
    "D1": "Team Formation",
    "D2": "Problem Description",
    "D3": "Containment Actions",
    "D4": "Root Cause Analysis",
    "D5": "Permanent Corrective Actions",
    "D6": "Implement & Validate",
    "D7": "Prevent Recurrence",
    "D8": "Congratulate Team"
}

data = []
for step, label in steps.items():
    entry = st.session_state["8d_data"].get(step, "")
    data.append({"Step": step, "Discipline": label, "Details": entry})

df = pd.DataFrame(data)

# Export to Excel
buffer = io.BytesIO()
with pd.ExcelWriter(buffer, engine='xlsxwriter') as writer:
    df.to_excel(writer, index=False, sheet_name='8D Report')

st.download_button(
    label="📥 Download 8D Report as Excel",
    data=buffer.getvalue(),
    file_name="8D_Report.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)

