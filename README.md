# Employee Management API

This is a simple Employee Management API built using **FastAPI (Python)** and **PostgreSQL**.
It supports CRUD (Create, Read, Update, Delete) operations using stored procedures.

## 🚀 Features
- Create a new employee
- Retrieve all employees
- Retrieve a single employee by ID
- Update an existing employee (PUT / PATCH)
- Delete an employee

## 🛠 Tech Stack
- Python
- FastAPI
- PostgreSQL
- psycopg2
- Pydantic

## 📂 Folder Structure
app/
 ├── routes/
 ├── controllers/
 ├── schemas/
 └── config/

sql/
 └── employee_procedures.sql

## ✅ Prerequisites
- Python 3.9+
- PostgreSQL
- pip

## ⚙️ How to Run the Project
1. Install dependencies  
   ```bash
   pip install -r requirements.txt
    ```
## File run
2. uvicorn app.main:app --reload
