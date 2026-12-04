import pandas as pd
import streamlit as st
import services
from datetime import date

if "has_permission" not in st.session_state:
    st.session_state.has_permission = None

with st.form("check_permissions_form"):
    st.subheader(
        "Enter your Employee ID to see if you have permission to view current work hours."
    )
    user_id = st.text_input("Your Employee ID")
    check_submitted = st.form_submit_button("Submit")

if check_submitted:
    if user_id:
        st.session_state.has_permission = services.check_view_permission(user_id)
    else:
        st.session_state.has_permission = None
        st.error("All fields are required.")

if st.session_state.has_permission is True:
    st.subheader("Current Hours Worked Within Timeframe")
    with st.form("select_total_hours_form"):

        start_date = st.date_input(
            "Start Date",
            value=date(2025, 11, 10),
            key="start_date",
        )

        end_date = st.date_input(
            "Start Date",
            value=date(2025, 11, 10),
            key="end_date",
        )

        submitted = st.form_submit_button("Search")
    if submitted:
        if start_date and end_date:
            report_data = services.get_total_hours(start_date, end_date)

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
                st.warning(
                    "Total Hours with the Start Date and End Date entered does not exist."
                )
        else:
            st.error("All fields are required.")

elif st.session_state.has_permission is False:
    st.text("You do not have permission to view employee information.")
