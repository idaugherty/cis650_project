import pandas as pd
import streamlit as st
import repository


st.subheader("Select Employee Report Data")
with st.form("select_employee_report_data_form"):
    start_date = st.text_input(
        "Start Date (YYYY-MM-DD)",
        placeholder="2026-11-01",
        key="start_date",
    )
    end_date = st.text_input(
        "End Date (YYYY-MM-DD)",
        placeholder="2026-12-01",
        key="end_date",
    )
    submitted = st.form_submit_button("Search")
if submitted:
    if start_date and end_date:
        report_data = repository.get_report_data(start_date, end_date)

        if report_data:
            st.success(f"Report Data found.")
            report_table = pd.DataFrame([dict(row) for row in report_data]).rename(
                columns={
                    "EmployeeID": "Employee ID",
                    "EmployeeFirstName": "Employee First Name",
                    "EmployeeLastName": "Employee Last Name",
                    "EmployeeHireDate": "Employee Hire Date",
                    "ShiftID": "Shift ID",
                    "ShiftDay": "Shift Day",
                    "ShiftDate": "Shift Date",
                    "ShiftStartTime": "Shift Start Time",
                    "ShiftEndTime": "Shift End Time",
                    "ActualStartTime": "Actual Start Time",
                    "ActualEndTime": "Actual End Time",
                    "HoursWorked": "Hours Worked",
                    "WorkStatus": "Work Status",
                }
            )
            st.table(report_table, hide_index=True)
        else:
            st.warning("Report Data with the Start Date and End Date entered does not exist.")
    else:
        st.error("All fields are required.")