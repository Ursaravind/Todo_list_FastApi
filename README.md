
# FastAPI Todo App

A simple, clean, production-ready **Todo API** built using **FastAPI**, **PostgreSQL**, and **SQLAlchemy**.
This project contains a backend API with full CRUD operations.

---

## Features

* Create a new todo
* Get all todos
* Get a single todo
* Update todo
* Delete todo
* PostgreSQL database support
* Clean project structure
* Auto-generated API docs using Swagger (`/docs`)

---

## Project Structure

```
backend/
└── app/
    ├── main.py
    ├── database.py
    ├── models.py
    ├── schemas.py
    ├── routers/
    │   └── todos.py
    └── __init__.py
```

---

##  Technologies Used

* **FastAPI**
* **Uvicorn**
* **PostgreSQL**
* **SQLAlchemy ORM**
* **Pydantic**

---

## Installation

### 1. Clone the repository

```bash
git clone git@github.com:Ursaravind/Todo_list_FastApi.git
cd todo-fastapi/backend
```

---

### 2. Create Virtual Environment

```bash
python3 -m venv myvenv
source myvenv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Database Setup (PostgreSQL)

Create a database named `todo`:

```bash
psql -U postgres -c "CREATE DATABASE todo;"
```

Update your database connection URL inside `app/database.py`:

```python
DATABASE_URL = "postgresql+psycopg://postgres:<password>@localhost:5432/todo"
```

---

## Run the Application

Inside the `backend` directory:

```bash
uvicorn app.main:app --reload
```

Server will start on:

```
http://127.0.0.1:8000
```

---

##  API Documentation

FastAPI automatically generates docs:

* Swagger UI → [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* ReDoc → [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

##  API Endpoints

###  Create Todo

`POST /todos/`

### Get All Todos

`GET /todos/`

###  Get Todo by ID

`GET /todos/{todo_id}`

### Update Todo

`PUT /todos/{todo_id}`

### Delete Todo

`DELETE /todos/{todo_id}`

---

## Example Todo Object

```json
{
  "title": "Buy groceries",
  "description": "Milk, bread, eggs",
  "completed": false
}
```

---



##  Author

**Aravind Kumar**
Simple FastAPI practice project for learning backend development.

---
