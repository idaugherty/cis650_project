import streamlit as st
import services


st.title("HR System - Reports")
reports = services.list_reports()
st.subheader("Current Reports")
st.table([dict(report) for report in reports], hide_index=True)