import streamlit as st
import services
from config import (
    DEFAULT_REPORT_END_DATE,
    DEFAULT_REPORT_START_DATE,
    REPORT_FIELDS,
    REPORT_PERIODS,
    REPORT_TYPES,
)

st.subheader("Edit Report")
with st.form("report_modification_form"):
    report_id = st.text_input("Report ID")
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

employee_id = employee_id.strip()
report_id = report_id.strip()
if not employee_id or not report_id:
    st.error("Employee ID and Report ID are required.")
    st.stop()

try:
    report_data = services.edit_report(
        employee_id,
        report_id,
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
    st.success(f"Report {report_id} was updated.")
    if report_data:
        st.dataframe(report_data, hide_index=True)
    else:
        st.info("No records match the report criteria.")
