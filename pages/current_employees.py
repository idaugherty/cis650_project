import streamlit as st
import services


st.title("HR System - Employees")
employees = services.list_employees()
st.subheader("Current Employees")
st.dataframe([dict(employee) for employee in employees])