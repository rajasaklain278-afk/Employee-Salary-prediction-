import streamlit as st
from database import create_database
from auth import authentication
from dashboard import show_dashboard
from prediction import predict_salary

st.set_page_config(
    page_title="Employee Salary Prediction",
    page_icon="💼"
)

create_database()

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:

    authentication()

else:

    st.sidebar.success(
        "Welcome " + st.session_state["username"]
    )

    if st.sidebar.button("Logout"):
        st.session_state["logged_in"] = False
        st.rerun()

    show_dashboard()