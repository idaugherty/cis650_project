import streamlit as st
import services

with st.form("check_permissions_form"):
    st.subheader(
        "Enter your Employee ID to see if you have permission to select an employee."
    )
    user_id = st.text_input("Your Employee ID")
    check_submitted = st.form_submit_button("Submit")

if check_submitted:
    st.session_state.employee_lookup_viewer = user_id.strip()
    if not user_id.strip():
        st.error("Your Employee ID is required.")

viewer_id = st.session_state.get("employee_lookup_viewer")
if not viewer_id:
    st.stop()

try:
    services.check_view_permission(viewer_id)
except (PermissionError, ValueError) as error:
    del st.session_state.employee_lookup_viewer
    st.error(str(error))
    st.stop()

st.subheader("Select Employee")
with st.form("select_employee_form"):
    employee_id = st.text_input("Employee ID")
    search_submitted = st.form_submit_button("Search")

if search_submitted:
    if not employee_id.strip():
        st.error("Employee ID is required.")
        st.stop()
    employee_information = services.get_employee(employee_id.strip())
    if employee_information:
        st.success("Employee found.")
        st.dataframe([dict(employee_information)])
    else:
        st.warning("Employee with the Employee ID entered does not exist.")
