import streamlit as st
import repository 

st.subheader("Select Report")
with st.form("select_report_form"):
    report_id = st.text_input("Report ID")
    submitted = st.form_submit_button("Search")
if submitted:
    if report_id:
        report_information = repository.get_report(report_id)

        if report_information:
            st.success(f"Report found.")
            st.dataframe(
                [dict(report_information)],
            )
        else:
            st.warning("Report with the Report ID entered does not exist.")
    else:
        st.error("All fields are required.")