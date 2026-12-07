from functools import partial

import streamlit as st
import services

st.subheader("Select Report")
with st.form("select_report_form"):
    report_id = st.text_input("Report ID")
    employee_id = st.text_input("Your Employee ID")
    submitted = st.form_submit_button("Search")
    export_requested = st.form_submit_button("Prepare CSV export")

if not (submitted or export_requested):
    st.stop()

report_id = report_id.strip()
employee_id = employee_id.strip()
if not report_id:
    st.error("Report ID is required.")
    st.stop()
if not employee_id:
    st.error("Employee ID is required.")
    st.stop()

if submitted:
    try:
        report_information, _ = services.review_report(employee_id, report_id)
    except (PermissionError, ValueError) as error:
        st.error(str(error))
        st.stop()
    st.success("Report found.")
    st.table([dict(report_information)])

if export_requested:
    try:
        report_information, _ = services.get_exportable_report(employee_id, report_id)
    except (PermissionError, ValueError) as error:
        st.error(str(error))
        st.stop()
    st.download_button(
        "Download CSV",
        data=partial(services.export_report, employee_id, report_id),
        file_name=f"report-{report_information['ReportID']}.csv",
        mime="text/csv",
        on_click="ignore",
    )
