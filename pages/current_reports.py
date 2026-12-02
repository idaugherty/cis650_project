import streamlit as st
import repository


st.title("HR System - Reports")
report_dataframe = repository.get_all_reports()
st.subheader("Current Reports")
st.dataframe(report_dataframe)