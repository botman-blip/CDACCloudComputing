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

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)