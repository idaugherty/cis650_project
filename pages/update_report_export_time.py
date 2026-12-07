from datetime import datetime, timedelta

import streamlit as st
import services

st.subheader("Update Report Export Time")
with st.form("update_report_export_time"):
    export_date = st.date_input(
        "Report Export Date",
        key="report_export_date",
    )
    export_time = st.time_input(
        "Report Export Time",
        key="report_export_time",
        step=timedelta(minutes=1),
    )

    report_id = st.text_input("Report ID")
    employee_id = st.text_input("Employee ID")
    submitted = st.form_submit_button("Submit and Save Export Time")
if submitted:
    if (
        export_date is not None
        and export_time is not None
        and report_id.strip()
        and employee_id.strip()
    ):
        timestamp = datetime.combine(export_date, export_time).isoformat(sep=" ")
        try:
            services.record_export_time(employee_id.strip(), report_id.strip(), timestamp)
        except (PermissionError, ValueError) as error:
            st.error(str(error))
        else:
            st.success("Report export time updated.")
    else:
        st.error("All fields are required.")
