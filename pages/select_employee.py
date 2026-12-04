import streamlit as st
import services

if "has_permission" not in st.session_state:
    st.session_state.has_permission = None

with st.form("check_permissions_form"):
    st.subheader(
        "Enter your Employee ID to see if you have permission to select an employee."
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
    st.subheader("Select Employee")
    with st.form("select_employee_form"):
        employee_id = st.text_input("Employee ID")
        search_submitted = st.form_submit_button("Search")

    if search_submitted:
        if employee_id:
            employee_information = services.get_employee(employee_id)
            if employee_information:
                st.success("Employee found.")
                st.dataframe([dict(employee_information)])
            else:
                st.warning("Employee with the Employee ID entered does not exist.")
        else:
            st.error("All fields are required.")
elif st.session_state.has_permission is False:
    st.text("You do not have permission to view employee information.")
