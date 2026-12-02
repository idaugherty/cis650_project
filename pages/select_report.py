from functools import partial

import streamlit as st
import repository
import services

st.subheader("Select Report")
with st.form("select_report_form"):
    report_id = st.text_input("Report ID")
    employee_id = st.text_input("Employee ID for CSV export")
    submitted = st.form_submit_button("Search")
    export_requested = st.form_submit_button("Prepare CSV export")

if not (submitted or export_requested):
    st.stop()
if not report_id:
    st.error("Report ID is required.")
    st.stop()

report_information = repository.get_report(report_id)
if report_information is None:
    st.warning("Report with the Report ID entered does not exist.")
    st.stop()

if submitted:
    st.success("Report found.")
    st.table([dict(report_information)], hide_index=True)

if export_requested:
    try:
        services.check_export_permission(employee_id)
    except PermissionError as error:
        st.error(str(error))
    else:
        st.download_button(
            "Download CSV",
            data=partial(services.export_report, employee_id, report_id),
            file_name=f"report-{report_information['ReportID']}.csv",
            mime="text/csv",
            on_click="ignore",
        )