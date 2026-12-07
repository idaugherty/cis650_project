import streamlit as st
import services

st.title("HR System - Reports")
st.subheader("Check Employee Permissions")
with st.form("employee_permissions_check_form"):
    employee_id = st.text_input("Employee ID")
    submitted = st.form_submit_button("Submit")

if not submitted:
    st.stop()
if not employee_id.strip():
    st.error("Employee ID is required.")
    st.stop()

try:
    reports = services.get_saved_reports(employee_id.strip())
except (PermissionError, ValueError) as error:
    st.error(str(error))
else:
    st.subheader("Current Reports")
    if reports:
        st.table([dict(report) for report in reports])
    else:
        st.info("No reports have been saved.")
