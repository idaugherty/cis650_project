import streamlit as st
import repository


st.title("HR System - Reports")
reports = repository.get_all_reports()
st.subheader("Current Reports")
st.table([dict(report) for report in reports], hide_index=True)