import streamlit as st
import services

st.title("HR System - Employees")
st.subheader("Check Employee Permissions")
with st.form("employee_permissions_form"):
    employee_id = st.text_input("Employee ID")
    submitted = st.form_submit_button("Submitted")
    if submitted:
        if employee_id:
            try:
                employees = services.get_employees(employee_id)
                st.subheader("Current Employees")
                st.dataframe(
                    [dict(employee) for employee in employees],
                    column_config={
                        "EmployeeID": "Employee ID",
                        "EmployeeFirstName": "Employee First Name",
                        "EmployeeLastName": "Employee Last Name",
                        "EmployeeDateOfBirth": "Employee Date of Birth",
                        "EmployeeAddress": "Employee Address",
                        "EmployeeHireDate": "Employee Hire Date",
                        "UserRole": "User Role",
                        "CanViewEmployees": "Can View Employees",
                        "CanExportReports": "Can Export Reports",
                    },
                )
            except PermissionError as error:
                st.error(str(error))

        else:
            st.success(
                f"Employees are display. Employee {employee_id} has persmission to view employee information"
            )
    else:
        st.error("All fields are required.")
