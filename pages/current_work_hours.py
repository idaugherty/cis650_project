import pandas as pd
import streamlit as st
import services
from config import DEFAULT_REPORT_END_DATE, DEFAULT_REPORT_START_DATE

with st.form("check_permissions_form"):
    st.subheader(
        "Enter your Employee ID to see if you have permission to view current work hours."
    )
    user_id = st.text_input("Your Employee ID")
    check_submitted = st.form_submit_button("Submit")

if check_submitted:
    st.session_state.work_hours_viewer = user_id.strip()
    if not user_id.strip():
        st.error("Your Employee ID is required.")

viewer_id = st.session_state.get("work_hours_viewer")
if not viewer_id:
    st.stop()

try:
    services.check_view_permission(viewer_id)
except (PermissionError, ValueError) as error:
    del st.session_state.work_hours_viewer
    st.error(str(error))
    st.stop()

st.subheader("Current Hours Worked Within Timeframe")
with st.form("select_total_hours_form"):
    start_date = st.date_input("Start Date", value=DEFAULT_REPORT_START_DATE)
    end_date = st.date_input("End Date", value=DEFAULT_REPORT_END_DATE)
    submitted = st.form_submit_button("Search")

if not submitted:
    st.stop()
if not start_date or not end_date:
    st.error("Start and end dates are required.")
    st.stop()

try:
    report_data = services.get_total_hours(start_date, end_date)
except ValueError as error:
    st.error(str(error))
else:
    if report_data:
        st.success("Total hours found.")
        report_table = pd.DataFrame([dict(row) for row in report_data]).rename(
            columns={
                "EmployeeID": "Employee ID",
                "EmployeeFirstName": "Employee First Name",
                "EmployeeLastName": "Employee Last Name",
                "TotalHoursWorked": "Total Hours Worked",
            }
        )
        st.table(report_table, hide_index=True)
    else:
        st.warning("No completed work was found in the selected date range.")
