# EMP Management API

## Technology
- Python
- Flask
- Git
- Github
- VS Code

## Run this App
```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe app.py
```

The API uses a local SQLite database named `employees.db`. It is created
automatically next to `app.py` the first time the application runs and starts
with two example employees.

## Read employee data

Use an API client such as Postman, or `curl`, to read employees from the database:

| Method | URL | Purpose |
| --- | --- | --- |
| GET | `/employees` | List all employees |
| GET | `/employees/1` | Get one employee by ID |