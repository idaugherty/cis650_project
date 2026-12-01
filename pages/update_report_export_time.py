import streamlit as st
import repository

st.subheader("Update Report Export Time")
with st.form("update_report_export_time"):
    export_time = st.text_input(
        "Report Export Time (YYYY-MM-DD HH:MM:SS)",
        placeholder="2026-11-01 12:00:00",
        key="export_time",
    )
    report_id = st.text_input("Report ID")
    submitted = st.form_submit_button("Submit and Save Export TIme")
if submitted:
    if export_time and report_id:
        export_time_bool = repository.update_export_time(report_id, export_time)
        st.success(f"Report Export Time record updated: {export_time_bool}")
    else:
        st.error("All fields are required.")
