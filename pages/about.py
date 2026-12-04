from pathlib import Path

import streamlit as st


st.title("About the HR System")
st.write(
    "This is an HR System created to fulfill a class project. " \
    "This Project is intended to fulfill the following user story: " \
    "As a HR administrator, I want to generate reports so that I can support work enforce planning."
)

st.write("Below is the contents of our README.md file.")

readme_path = Path(__file__).resolve().parent.parent / "README.md"
st.markdown(readme_path.read_text(encoding="utf-8"))