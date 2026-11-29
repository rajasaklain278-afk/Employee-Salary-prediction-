import streamlit as st
from database import signup_user, login_user

def authentication():

    st.title("Employee Salary Prediction System")

    choice = st.sidebar.selectbox(
        "Select Option",
        ["Login", "Signup"]
    )

    if choice == "Signup":

        st.subheader("Create New Account")

        username = st.text_input("Enter Username")
        password = st.text_input(
            "Enter Password",
            type="password"
        )

        if st.button("Signup"):

            if username and password:

                result = signup_user(username, password)

                if result:
                    st.success("Account created successfully!")
                else:
                    st.error("Username already exists!")

            else:
                st.warning("Please fill all fields.")

    else:

        st.subheader("Login to Your Account")

        username = st.text_input("Enter Username")
        password = st.text_input(
            "Enter Password",
            type="password"
        )

        if st.button("Login"):

            if login_user(username, password):

                st.session_state["logged_in"] = True
                st.session_state["username"] = username

                st.success("Login Successful!")

                st.rerun()

            else:
                st.error("Invalid username or password!")