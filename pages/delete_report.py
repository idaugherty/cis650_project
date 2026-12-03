import streamlit as st
import services

st.title("HR System - Delete Report")
st.subheader("Delete Reports")
with st.form("delete_report_form"):
    employee_id = st.text_input("Employee ID")
    report_id = st.text_input("Report ID")
    submitted = st.form_submit_button("Submitted")
    if submitted:
        if employee_id and report_id:
            try:
                employees = services.remove_report(employee_id, report_id)
                st.subheader("Deleted Report")
                st.text(
                    f"Report {report_id} is successfully deleted by Employee {employee_id}."
                )

            except PermissionError as error:
                st.error(str(error))

        else:
            st.error(f"Report {report_id} does not exist.")
    else:
        st.error("All fields are required.")
