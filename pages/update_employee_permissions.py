import streamlit as st
import services

st.subheader("Update Employee Permissions")
with st.form("employee_update_form"):
    employee_id = st.text_input("EmployeeID")
    can_view_employees = st.text_input("CanViewEmployees")
    can_export_reports = st.text_input("CanExportReports")
    submitted = st.form_submit_button("Submit and Save Employee Permissions")
if submitted:
    if employee_id and can_view_employees and can_export_reports:
        try:
            updated = services.update_employee_permissions(
                employee_id, can_view_employees, can_export_reports
            )
        except ValueError as error:
            st.error(str(error))
        else:
            if updated:
                st.success(f"Employee permission record updated. EmployeeID: {employee_id}")
            else:
                st.error("Employee does not exist.")
    else:
        st.error("All fields are required.")