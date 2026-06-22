import mysql.connector
import random

# 1. MySQL Connection Setup
db_connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="laiba@18",  # <-- Yahan apna MySQL password likhein
    database="de_optimization_db"
)
cursor = db_connection.cursor()

print("Creating fresh and simple tables...")

# 2. Aik simple Employee table banate hain
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    emp_id INT AUTO_INCREMENT PRIMARY KEY,
    emp_name VARCHAR(100),
    department VARCHAR(50),
    salary INT,
    joining_year INT
);
""")

print("Generating 100,000 fresh employee records...")

# 3. Fake lists for generation
first_names = ["Ali", "Ahmed", "Laiba", "Zainab", "Fatima", "Hamza", "Bilal", "Sana", "Ayesha", "Omar", "Usman", "Sara"]
last_names = ["Khan", "Ahmed", "Naeem", "Siddiqui", "Malik", "Shah", "Bhatti", "Javed", "Rehman"]
departments = ["IT", "HR", "Finance", "Marketing", "Operations", "Sales"]

employee_data = []

# 1 Lakh simple rows generate karte hain
for i in range(100000):
    full_name = random.choice(first_names) + " " + random.choice(last_names)
    dept = random.choice(departments)
    sal = random.randint(30000, 250000) # Salary range 30k se 2.5 Lakh
    year = random.randint(2015, 2026)    # Joining year
    employee_data.append((full_name, dept, sal, year))

# Database mien data load karte hain
cursor.executemany(
    "INSERT INTO employees (emp_name, department, salary, joining_year) VALUES (%s, %s, %s, %s)", 
    employee_data
)

db_connection.commit()
cursor.close()
db_connection.close()

print("🎉 Success! 100,000 fresh employee records loaded without any mess!")