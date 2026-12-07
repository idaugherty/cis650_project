#main application that is ran with streamlit
#use Facility_Reservation from inclass_exercises as reference for the app
import streamlit as st

def home():
    st.title("Welcome to the HR System")
    st.write("Use the sidebar to navigate")
pg = st.navigation([
    st.Page(home, title="Home", icon="🏠", default=True), #type Windows + . to select an emoji
    st.Page("pages/about.py", title="About", icon="ℹ️"),
    st.Page("pages/select_employee.py", title="Select Employee", icon="🧍"),
    st.Page("pages/current_employees.py", title="Current Employees", icon="🧑‍🤝‍🧑"),
    st.Page("pages/update_employee_permissions.py", title="Update Employee Permissions", icon="🧍"),
    st.Page("pages/current_work_hours.py", title="Current Work Hours Per Employee", icon="🕰️"),
    st.Page("pages/create_report.py", title="Create a Report", icon="📄"),
    st.Page("pages/select_report.py", title="Select A Report", icon="📄"),
    st.Page("pages/current_reports.py", title="Current Reports", icon="📄"),
    st.Page("pages/update_report.py", title="Update a Report", icon="📄"),
    st.Page("pages/update_report_export_time.py", title="Update a Report's Export Time", icon="🕰️"),
    st.Page("pages/delete_report.py", title="Delete Report", icon="❌"),
])

pg.run()
