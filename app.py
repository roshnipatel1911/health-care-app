from flask import Flask
import pymysql

app = Flask(__name__)

DB_HOST = "10.0.2.94"
DB_USER = "healthcare_user"
DB_PASS = "HealthcarePass123"
DB_NAME = "healthcare_db"

@app.route('/')
def home():
    return "Healthcare Appointment Management Platform - Running!"

@app.route('/health')
def health():
    try:
        conn = pymysql.connect(host=DB_HOST, user=DB_USER, password=DB_PASS, database=DB_NAME)
        conn.close()
        return "OK - Database connection successful", 200
    except Exception as e:
        return f"Database connection failed: {str(e)}", 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
