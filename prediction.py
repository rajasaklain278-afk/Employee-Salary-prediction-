import pandas as pd
from sklearn.linear_model import LinearRegression

def predict_salary(experience, education, job):

    # Sample training data
    data = {
        "Experience": [0, 1, 2, 3, 4, 5, 6, 7, 8, 10,
                       1, 3, 5, 7, 9],
        "Education": [0, 1, 2, 2, 3, 2, 3, 3, 4, 4,
                      2, 3, 2, 4, 4],
        "Job": [0, 0, 0, 1, 1, 3, 3, 1, 4, 2,
                3, 4, 0, 2, 4],
        "Salary": [30000, 35000, 45000, 55000, 65000,
                   70000, 85000, 95000, 120000, 150000,
                   50000, 80000, 60000, 130000, 160000]
    }

    df = pd.DataFrame(data)

    # Convert education into numbers
    education_map = {
        "Matric": 0,
        "Intermediate": 1,
        "Bachelor": 2,
        "Master": 3,
        "PhD": 4
    }

    # Convert job into numbers
    job_map = {
        "Junior Developer": 0,
        "Senior Developer": 1,
        "Manager": 2,
        "Data Analyst": 3,
        "AI Engineer": 4
    }

    # Train machine learning model
    X = df[["Experience", "Education", "Job"]]
    y = df["Salary"]

    model = LinearRegression()
    model.fit(X, y)

    # Predict new employee salary
    new_employee = pd.DataFrame([{
        "Experience": experience,
        "Education": education_map[education],
        "Job": job_map[job]
    }])

    salary = model.predict(new_employee)[0]

    return round(salary)