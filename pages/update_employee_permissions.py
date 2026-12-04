import streamlit as st
import services

st.subheader("Update Employee Permissions")
with st.form("employee_update_form"):
    admin_id = st.text_input("Your Employee ID")
    employee_id = st.text_input("Employee ID")
    can_view_employees = st.number_input(
        label="CanViewEmployees", min_value=0, max_value=1
    )
    can_export_reports = st.number_input(
        label="CanExportReports", min_value=0, max_value=1
    )
    submitted = st.form_submit_button("Submit and Save Employee Permissions")
if submitted:
    if admin_id and employee_id and can_view_employees and can_export_reports:
        try:
            updated = services.assign_permissions(
                admin_id, employee_id, can_view_employees, can_export_reports
            )
        except ValueError as error:
            st.error(str(error))
        else:
            if updated:
                st.success(
                    f"Employee permission record updated. EmployeeID: {employee_id}"
                )
            else:
                st.error("Employee does not exist.")
    else:
        st.error("All fields are required.")
