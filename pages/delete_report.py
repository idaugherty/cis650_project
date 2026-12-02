import streamlit as st
import repository

st.subheader("Delete Report")
with st.form("delete_report_form"):
    report_id = st.text_input("Report ID")
    submitted = st.form_submit_button("Delete Report")
if submitted:
    if  report_id:
        report_bool = repository.delete_report(report_id)
        st.success(f"Report was Deleted: {report_bool}")
    else:
        st.error("All fields are required.")