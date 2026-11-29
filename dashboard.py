import streamlit as st
from prediction import predict_salary

def show_dashboard():

    st.title("Employee Salary Prediction System")
    st.header("Employee Details")

    name = st.text_input("Employee Name")

    age = st.number_input(
        "Employee Age",
        min_value=18,
        max_value=65,
        value=25
    )

    education = st.selectbox(
        "Education",
        ["Matric", "Intermediate", "Bachelor", "Master", "PhD"]
    )

    experience = st.number_input(
        "Years of Experience",
        min_value=0,
        max_value=40,
        value=1
    )

    job = st.selectbox(
        "Job Position",
        [
            "Junior Developer",
            "Senior Developer",
            "Manager",
            "Data Analyst",
            "AI Engineer"
        ]
    )

    if st.button("Predict Salary"):

        if name:
            salary = predict_salary(
                experience,
                education,
                job
            )

            st.success("Employee Details Submitted!")
            st.write("Employee Name:", name)
            st.write("Age:", age)
            st.write("Education:", education)
            st.write("Experience:", experience)
            st.write("Job Position:", job)

            st.subheader("Predicted Salary")
            st.success(f"Rs. {salary:,.0f}")

        else:
            st.warning("Please enter Employee Name")