import streamlit as st
import services

st.title("HR System - Employees")
st.subheader("Check Employee Permissions")
with st.form("employee_permissions_form"):
    employee_id = st.text_input("Employee ID")
    submitted = st.form_submit_button("Submit")

if not submitted:
    st.stop()
if not employee_id.strip():
    st.error("Employee ID is required.")
    st.stop()

try:
    employees = services.get_employees(employee_id.strip())
except (PermissionError, ValueError) as error:
    st.error(str(error))
else:
    st.subheader("Current Employees")
    st.dataframe(
        [dict(employee) for employee in employees],
        column_config={
            "EmployeeID": "Employee ID",
            "EmployeeFirstName": "Employee First Name",
            "EmployeeLastName": "Employee Last Name",
            "EmployeeHireDate": "Employee Hire Date",
            "UserRole": "User Role",
            "CanViewEmployees": "Can View Employees",
            "CanExportReports": "Can Export Reports",
        },
    )
