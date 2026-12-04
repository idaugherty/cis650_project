import streamlit as st
import services

st.title("HR System - Reports")
st.subheader("Check Employee Permissions")
with st.form("employee_permissions_check_form"):
    employee_id = st.text_input("Employee ID")
    submitted = st.form_submit_button("Submitted")
    if submitted:
        if employee_id:
            try:
                reports = services.get_saved_reports(employee_id)
                st.subheader("Current Reports")
                st.table([dict(report) for report in reports])
            except PermissionError as error:
                st.error(str(error))

        else:
            st.success(
                f"Reports are display. Employee {employee_id} has persmission to view report information"
            )
    else:
        st.error("All fields are required.")
