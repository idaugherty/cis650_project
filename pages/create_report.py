import streamlit as st
import repository
import json

st.subheader("New Report")
with st.form("report_entry_form"):
    report_name = st.text_input("Report Name")
    report_type = st.selectbox(
        "Select a Report Type",
        options=["Hours Worked", "Shift Records", "Work Status"],
        index=None,
        placeholder="Choose option or Type",
        accept_new_options=True,
        key="report_type",
    )
    if report_type:
        st.write("Saved text:", report_type)

    report_period = st.selectbox(
        "Select a Report Period",
        options=["Weekly", "Monthly", "Daily"],
        index=None,
        placeholder="Choose option",
        accept_new_options=False,
        key= "report_period",
    )

    # 'choice' is saved directly as a string (or None if empty)
    if report_period:
        st.write("Saved text:", report_period)
    # report_period = st.text_input("Report Period")
    report_start_date = st.text_input(
        "Report Start Date (YYYY-MM-DD)",
        placeholder="2026-11-01",
        key="report_start_date",
    )
    report_end_date = st.text_input(
        "Report End Date (YYYY-MM-DD)",
        placeholder="2026-11-01",
        key="report_end_date",
    )
    # report_selected_fields = st.text_input("Report Selected Fields")
    report_selected_fields = st.multiselect(
        "Select items",
        ["EmployeeID", "ShiftDate", "HoursWorked", "ShiftStartTime", "ShiftEndTime"],
        default=["EmployeeID"],
    )

    report_generated_time = st.text_input(
        "Report Generation Time (YYYY-MM-DD HH:MM:SS)",
        placeholder="2026-11-01 00:00:00",
        key="report_generated_time",
    )
    employee_id = st.text_input("Employee ID")
    submitted = st.form_submit_button("Submit and Save Report")
if submitted:
    if (
        report_name
        and report_type
        and report_period
        and report_start_date
        and report_end_date
        and report_selected_fields
        and report_generated_time
        and employee_id
    ):
        try:
            new_report_id = repository.create_report(
                report_name,
                report_type,
                report_period,
                report_start_date,
                report_end_date,
                json.dumps(report_selected_fields),
                report_generated_time,
                employee_id,
            )
        except PermissionError as error:
            st.error(str(error))
        else:
            st.success(f"Report record created.  Report ID: {new_report_id}")
    else:
        st.error("All fields are required.")
