import streamlit as st
import services
from config import REPORT_FIELDS, REPORT_PERIODS, REPORT_TYPES
from datetime import date

st.subheader("Edit Report")
with st.form("report_modification_form"):
    report_id = st.text_input("Report ID")
    report_name = st.text_input("Report Name")
    report_type = st.selectbox(
        "Select a Report Type",
        options=REPORT_TYPES,
        index=None,
        placeholder="Choose option or Type",
        accept_new_options=True,
        key="report_type",
    )
    if report_type:
        st.write("Saved text:", report_type)

    report_period = st.selectbox(
        "Select a Report Period",
        options=REPORT_PERIODS,
        index=None,
        placeholder="Choose option",
        accept_new_options=False,
        key="report_period",
    )
    
    # 'choice' is saved directly as a string (or None if empty)
    if report_period:
        st.write("Saved text:", report_period)
    # report_period = st.text_input("Report Period")
    report_start_date = st.date_input(
        "Select a start date",
        value=date(2025, 11, 3),
        key="report_start_date",
    )
    report_end_date = st.date_input(
        "Select an end date",
        value=date(2025, 11, 10),
        key="report_end_date",
    )
    # report_selected_fields = st.text_input("Report Selected Fields")
    report_selected_fields = st.multiselect(
        "Select items",
        REPORT_FIELDS,
        default=["EmployeeID"],
    )

    employee_id = st.text_input("Employee ID")
    submitted = st.form_submit_button("Submit and Save Report")
if submitted:
    if (
        report_id
        and report_name
        and report_type
        and report_period
        and report_start_date
        and report_end_date
        and report_selected_fields
        and employee_id
    ):
        try:
            edited_report = services.edit_report(
                employee_id,
                report_id,
                report_name,
                report_type,
                report_period,
                report_start_date,
                report_end_date,
                report_selected_fields
            )
        except PermissionError as error:
            st.error(str(error))
        else:
            st.success(f"Report record edited.  Report: {edited_report}")
    else:
        st.error("All fields are required.")
