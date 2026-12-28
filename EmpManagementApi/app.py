from flask import Flask

app = Flask(__name__)

@app.get('/')
def home():
    return {
        "message": "Welcome to EMP Management API!",
        "application": "EMP Management API",
        "version": "1.0.0"
    }

if __name__ == '__main__':
    app.run(debug=True)