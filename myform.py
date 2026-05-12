#!/usr/bin/env python
# coding: utf-8

# In[1]:


import streamlit as st
import sqlite3
import pandas as pd
import smtplib
from email.mime.text import MIMEText
import os
from dotenv import load_dotenv


# In[3]:


conn = sqlite3.connect("students.db")

cursor = conn.cursor()


# In[7]:


cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    course TEXT
)
""")
conn.commit()


# In[4]:


st.title("Student Registration Form")

name = st.text_input("Enter Name")
email = st.text_input("Enter Email")
course = st.text_input("Enter Course")


if st.button("Submit"):

    cursor.execute(
        "INSERT INTO students(name,email,course) VALUES(?,?,?)",
        (name,email,course)
    )

    conn.commit()

    

    load_dotenv()

    sender_email = os.getenv("EMAIL_USER")
    sender_password = os.getenv("EMAIL_PASS")

    receiver_email = email

    subject = "Registration Successful"

    body = f"""
    Hello {name},
    
    Your registration was successful.
    
    Course: {course}
    
    Thank You
    """

    msg = MIMEText(body)

    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = receiver_email

    try:

        server = smtplib.SMTP("smtp.gmail.com", 587)

        server.starttls()

        server.login(sender_email, sender_password)

        server.sendmail(
            sender_email,
            receiver_email,
            msg.as_string()
        )

        server.quit()

        st.success("Registration Successful")
        st.info("Email Sent Successfully")

    except Exception as e:

        st.error(f"Email Error: {e}")



# SHOW DATA


st.subheader("Student Records")

cursor.execute("SELECT * FROM students")

data = cursor.fetchall()

df = pd.DataFrame(
    data,
    columns=["ID","Name","Email","Course"]
)

st.dataframe(df)


# In[ ]:


os.system("streamlit run myform.py")


# In[ ]:




