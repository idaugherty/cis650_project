from datetime import datetime, timedelta

import streamlit as st
import services

st.subheader("Update Report Export Time")
with st.form("update_report_export_time"):
    default_export_time = datetime(2026, 11, 1, 12, 0)
    export_date = st.date_input(
        "Report Export Date",
        value=default_export_time.date(),
    )
    export_time = st.time_input(
        "Report Export Time",
        value=default_export_time.time(),
        step=timedelta(minutes=1),
    )

    string_time = datetime.combine(export_date, export_time).strftime(
        "%Y-%m-%d %H:%M:%S"
    )
    st.write("Formatted output:", string_time)
    report_id = st.text_input("Report ID")
    employee_id = st.text_input("Employee ID")
    submitted = st.form_submit_button("Submit and Save Export Time")
if submitted:
    if export_time and report_id and employee_id:
        try:
            services.record_export_time(employee_id, report_id, string_time)
        except (PermissionError, ValueError) as error:
            st.error(str(error))
        else:
            st.success("Report export time updated.")
    else:
        st.error("All fields are required.")
