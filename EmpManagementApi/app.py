from flask import Flask

app = Flask(__name__)

employees = [
    {
        'id': 1,
        'name': 'John Doe',
        'city': 'New York',
        'department': 'Engineering'
    },
    {
        'id': 2,
        'name': 'Jane Smith',
        'city': 'Los Angeles',
        'department': 'Marketing'
    }
]



@app.get('/')
def home():
    return {
        "message": "Welcome to EMP Management API!",
        "application": "EMP Management API",
        "version": "1.0.0"
    }

@app.get('/employees')
def get_employees():
    return {
        "employees": employees
    }

@app.get('/employees/<int:employee_id>')
def get_employee(employee_id):
    employee = next((emp for emp in employees if emp['id'] == employee_id), None)
    if employee:
        return {
            "employee": employee
        }
    else:
        return {
            "message": "Employee not found"
        }, 404

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)