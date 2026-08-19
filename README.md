# 🎓 Student Management System

A simple and user-friendly **Student Management System** built with **Python, OOP, JSON, and Streamlit**.

This project allows you to manage students, teachers, and student academic records through a clean and interactive web interface.

## 🚀 Features

* 👨‍🎓 Register students
* 👨‍🏫 Register teachers
* 📊 Add student grades
* 🔍 View student details
* 📋 View all students
* 📋 View all teachers
* 📈 Calculate student average marks
* 💾 Store data permanently using JSON
* 🎨 Interactive Streamlit dashboard
* ✉️ Basic email validation
* 🔐 Prevent duplicate student roll numbers and teacher IDs

## 🛠️ Technologies Used

* **Python**
* **Object-Oriented Programming (OOP)**
* **Abstract Base Classes (ABC)**
* **JSON**
* **Pathlib**
* **Streamlit**

## 📂 Project Structure

```text
Student-Management-System/
│
├── app.py
├── school_informations.json
└── README.md
```

## 🧠 OOP Concepts Used

This project demonstrates several Python OOP concepts:

* Abstract classes
* Abstract methods
* Inheritance
* Method overriding
* Static methods
* Encapsulation through class-based design

The main classes are:

```text
Persons
   ├── Students
   └── Teachers
```

## 💾 Data Storage

Student and teacher information is stored locally in:

```text
school_informations.json
```

Example student data:

```json
{
    "name": "Rahul",
    "age": 18,
    "email_id": "rahul@example.com",
    "roll_no": "101",
    "grade": {
        "Python": 85,
        "Maths": 90
    }
}
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/Student-Management-System.git
```

Move into the project folder:

```bash
cd Student-Management-System
```

Install Streamlit:

```bash
pip install streamlit
```

## ▶️ Run the Project

Run the following command:

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 Dashboard

The application provides a dashboard where you can:

* See total students
* See total teachers
* Track grades
* Register new students
* Register new teachers
* Manage student academic records

## 🔮 Future Improvements

Some features that can be added in the future:

* 🔐 Admin login system
* ✏️ Update student information
* 🗑️ Delete student/teacher records
* 📅 Student attendance system
* 📊 Advanced performance charts
* 🏆 Student ranking system
* 📑 Export reports to PDF/Excel
* 🔎 Advanced search and filtering
* ☁️ Online database integration

## 👨‍💻 Author

**Krishna Sahu**

Built as a Python + Streamlit project to practice **OOP, file handling, JSON, and web application development**.

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.
