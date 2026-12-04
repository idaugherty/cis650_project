import streamlit as st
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

report_information, _ = services.review_report(employee_id, report_id)

if submitted:
    st.success("Report found.")
    st.table([dict(report_information)])

if export_requested:
    try:
        csv_data = services.export_report(employee_id, report_id)
    except PermissionError as error:
        st.error(str(error))
    else:
        st.download_button(
            "Download CSV",
            data=csv_data,
            file_name=f"report-{report_information['ReportID']}.csv",
            mime="text/csv",
            on_click="ignore",
        )
