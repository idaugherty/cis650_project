import pandas as pd
import streamlit as st
import repository


st.subheader("Current Hours Worked Within Timeframe")
with st.form("select_total_hours_form"):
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
        report_data = repository.get_total_hours(start_date, end_date)

        if report_data:
            st.success(f"Total Hours found.")
            report_table = pd.DataFrame([dict(row) for row in report_data]).rename(
                columns={
                    "EmployeeID": "Employee ID",
                    "EmployeeFirstName": "Employee First Name",
                    "EmployeeLastName": "Employee Last Name",
                    "TotalHoursWorked": "Total Hours Worked",
                }
            )
            st.table(report_table, hide_index=True)
        else:
            st.warning("Total Hours with the Start Date and End Date entered does not exist.")
    else:
        st.error("All fields are required.")