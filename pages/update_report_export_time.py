import streamlit as st
import services

st.subheader("Update Report Export Time")
with st.form("update_report_export_time"):
    export_time = st.text_input(
        "Report Export Time (YYYY-MM-DD HH:MM:SS)",
        placeholder="2026-11-01 12:00:00",
        key="export_time",
    )
    report_id = st.text_input("Report ID")
    employee_id = st.text_input("Employee ID")
    submitted = st.form_submit_button("Submit and Save Export Time")
if submitted:
    if export_time and report_id and employee_id:
        try:
            services.record_export_time(employee_id, report_id, export_time)
        except (PermissionError, ValueError) as error:
            st.error(str(error))
        else:
            st.success("Report export time updated.")
    else:
        st.error("All fields are required.")
