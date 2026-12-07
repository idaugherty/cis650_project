import streamlit as st
import services

st.title("HR System - Delete Report")
st.subheader("Delete Reports")
with st.form("delete_report_form"):
    employee_id = st.text_input("Employee ID")
    report_id = st.text_input("Report ID")
    submitted = st.form_submit_button("Delete Report")

if not submitted:
    st.stop()

employee_id = employee_id.strip()
report_id = report_id.strip()
if not employee_id or not report_id:
    st.error("Employee ID and Report ID are required.")
    st.stop()

try:
    services.remove_report(employee_id, report_id)
except (PermissionError, ValueError) as error:
    st.error(str(error))
else:
    st.success(f"Report {report_id} was deleted by Employee {employee_id}.")
