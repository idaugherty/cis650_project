import streamlit as st
import services

st.subheader("Delete Report")
with st.form("delete_report_form"):
    report_id = st.text_input("Report ID")
    submitted = st.form_submit_button("Delete Report")
if submitted:
    if report_id:
        if services.delete_report(report_id):
            st.success(f"Report deleted. Report ID: {report_id}")
        else:
            st.error("Report does not exist.")
    else:
        st.error("All fields are required.")