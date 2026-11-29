# Employee-Salary-prediction-
Employee Salary Prediction System

1. Project Objective

The main objective of this project is to develop a Machine Learning-based system that predicts the estimated salary of an employee based on their work experience, education level, and job position.

The system provides a simple interface where users can enter employee details and get an estimated salary.

2. Project Features

- User Registration and Login
- Secure Password Hashing using bcrypt
- SQLite Database Management
- Employee Information Input
- Age Selection
- Education Level Selection
- Work Experience Input
- Job Position Selection
- Salary Prediction using Machine Learning
- Linear Regression Model
- Estimated Salary Display in Pakistani Rupees (PKR)
- Logout Functionality
- User-Friendly Interface

3. Machine Learning Algorithm

Algorithm Used: Linear Regression

Linear Regression is a supervised Machine Learning algorithm used to predict numerical values.

In this project, Linear Regression is used to estimate employee salaries based on:

- Years of Experience
- Education Level
- Job Position

The model is trained using sample employee data and predicts an estimated salary for new employee information.

Machine Learning Type: Supervised Learning

Problem Type: Regression

4. Technologies Used

- Python: Main programming language.
- Streamlit: Used to create the web application interface.
- Pandas: Used for handling and organizing data.
- NumPy: Used for numerical operations.
- Scikit-learn: Used to build and train the Linear Regression model.
- SQLite: Used to store user account information.
- bcrypt: Used for secure password hashing.
- VS Code: Used as the development environment.

5. Project Structure

Employee_Salary_Prediction/
│
├── app.py
├── auth.py
├── database.py
├── dashboard.py
├── prediction.py
├── requirements.txt
│
└── README.md

6. Project Modules

1. app.py

The main application file. It controls the application flow, database initialization, login status, dashboard access, and logout functionality.

2. auth.py

Handles user registration, login, and authentication.

3. database.py

Creates and manages the SQLite database and stores user account information.

4. dashboard.py

Provides the dashboard where users enter employee details and view salary predictions.

5. prediction.py

Contains the Machine Learning model. It trains the Linear Regression algorithm and predicts estimated employee salaries.

6. requirements.txt

Contains the Python libraries required to run the project.

7. How to Run the Project

1. Install Python.
2. Install the required libraries:

pip install -r requirements.txt

3. Run the application:

streamlit run app.py

4. Open the application in your browser.
5. Create an account or log in.
6. Enter employee details.
7. Click on Predict Salary to view the estimated salary.

8. Disclaimer

This project is developed for educational and academic purposes. It uses a small sample dataset for training the Machine Learning model. Therefore, the predicted salaries are estimates and may not represent actual market salaries. The accuracy of predictions depends on the quality and quantity of training data.

9. Developer Information

Developer Name: Raja Saqlain Tahir

Project Title: Employee Salary Prediction System

Field: Artificial Intelligence

Programming Language: Python

Machine Learning Algorithm: Linear Regression
