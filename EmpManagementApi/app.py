import os
import sqlite3

from flask import Flask

app = Flask(__name__)

DATABASE = os.path.join(os.path.dirname(__file__), 'employees.db')


def initialize_database():
    database_exists = os.path.exists(DATABASE)

    with sqlite3.connect(DATABASE) as connection:
        connection.execute('''
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                city TEXT NOT NULL,
                department TEXT NOT NULL
            )
        ''')

        # Keep the original example employees, but only when creating the database.
        if not database_exists:
            connection.executemany(
                'INSERT INTO employees (name, city, department) VALUES (?, ?, ?)',
                [
                    ('John Doe', 'New York', 'Engineering'),
                    ('Jane Smith', 'Los Angeles', 'Marketing'),
                    ('Shibu', 'Las Vegas', 'Sales')
                ]
            )


def get_database_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


@app.get('/')
def home():
    return {
        "message": "Welcome to EMP Management API!",
        "application": "EMP Management API",
        "version": "1.0.0"
    }


@app.get('/employees')
def get_employees():
    connection = get_database_connection()
    employees = connection.execute(
        'SELECT id, name, city, department FROM employees'
    ).fetchall()
    connection.close()

    return {
        "employees": [dict(employee) for employee in employees]
    }


@app.get('/employees/<int:employee_id>')
def get_employee(employee_id):
    connection = get_database_connection()
    employee = connection.execute(
        'SELECT id, name, city, department FROM employees WHERE id = ?',
        (employee_id,)
    ).fetchone()
    connection.close()

    if employee is None:
        return {"message": "Employee not found"}, 404

    return {"employee": dict(employee)}


initialize_database()


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
