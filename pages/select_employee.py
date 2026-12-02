import streamlit as st
import repository 

st.subheader("Select Employee")
with st.form("select_employee_form"):
    employee_id = st.text_input("Employee ID")
    submitted = st.form_submit_button("Search")
if submitted:
    if employee_id:
        employee_information = repository.get_employee(employee_id)

        if employee_information:
            st.success(f"Employee found.")
            st.dataframe(
                [dict(employee_information)],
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
                }
            )
        else:
            st.warning("Employee with the EmployeeID entered does not exist.")
    else:
        st.error("All fields are required.")