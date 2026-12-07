import streamlit as st
import services
from config import (
    DEFAULT_REPORT_END_DATE,
    DEFAULT_REPORT_START_DATE,
    REPORT_FIELDS,
    REPORT_PERIODS,
    REPORT_TYPES,
)

st.subheader("New Report")
with st.form("report_entry_form"):
    report_name = st.text_input("Report Name")
    report_type = st.selectbox(
        "Select a Report Type",
        options=REPORT_TYPES,
        index=None,
        placeholder="Choose a report type",
        key="report_type",
    )

    report_period = st.selectbox(
        "Select a Report Period",
        options=REPORT_PERIODS,
        index=None,
        placeholder="Choose a report period",
        key="report_period",
    )

    report_start_date = st.date_input(
        "Select a start date",
        value=DEFAULT_REPORT_START_DATE,
        key="report_start_date",
    )
    report_end_date = st.date_input(
        "Select an end date",
        value=DEFAULT_REPORT_END_DATE,
        key="report_end_date",
    )
    report_selected_fields = st.multiselect(
        "Select report fields",
        REPORT_FIELDS,
        default=["EmployeeID"],
    )

    employee_id = st.text_input("Employee ID")
    submitted = st.form_submit_button("Submit and Save Report")
if not submitted:
    st.stop()
if not employee_id.strip():
    st.error("Employee ID is required.")
    st.stop()

try:
    report_id, report_data = services.generate_report(
        employee_id.strip(),
        report_name,
        report_type,
        report_period,
        report_start_date,
        report_end_date,
        report_selected_fields,
    )
except (PermissionError, ValueError) as error:
    st.error(str(error))
else:
    st.success(f"Report {report_id} was created.")
    if report_data:
        st.dataframe(report_data, hide_index=True)
    else:
        st.info("No records match the report criteria.")
