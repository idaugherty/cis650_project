import streamlit as st
import repository


st.title("HR System - Employees")
employee_dataframe = repository.get_all_employees()
st.subheader("Current Employees")
st.dataframe(employee_dataframe)