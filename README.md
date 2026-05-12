**Student Registration Form with Email Confirmation**

A simple registration system built using Python, Streamlit, and SQLite.

**This project allows users to:**

Register using a form
Store data in SQLite database
Receive confirmation email after registration

**Features**
User Registration Form
SQLite Database Integration
Automatic Database Creation
Email Confirmation System
Clean Streamlit UI
Secure Environment Variables using .env

**Technologies Used**
Python
Streamlit
SQLite
SMTP Email Service
python-dotenv

**Project Structure**
project/
│
├── app.py
├── students.db
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md


**Create Environment Variables**
Create a .env file in the project folder.

Example:
EMAIL_USER=yourgmail@gmail.com
EMAIL_PASS=your_app_password
