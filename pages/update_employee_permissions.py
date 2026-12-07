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
    if admin_id.strip() and employee_id.strip():
        try:
            updated = services.assign_permissions(
                admin_id.strip(),
                employee_id.strip(),
                can_view_employees,
                can_export_reports,
            )
        except (PermissionError, ValueError) as error:
            st.error(str(error))
        else:
            if updated:
                st.success(
                    f"Employee permission record updated. EmployeeID: {employee_id}"
                )
            else:
                st.error("Employee does not exist.")
    else:
        st.error("Both employee IDs are required.")
