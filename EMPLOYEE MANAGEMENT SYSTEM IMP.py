import mysql.connector as sql
import datetime as dt
import time

# ================= DATABASE CONNECTION (WITHOUT DB) =================
conn = sql.connect(
    host='localhost',
    user='root',
    password='SQL@123'
)
cur = conn.cursor()

# ================= CREATE DATABASE =================
cur.execute("CREATE DATABASE IF NOT EXISTS employees")
cur.execute("USE employees")

# ================= CREATE TABLES =================
cur.execute("""
CREATE TABLE IF NOT EXISTS log_id (
    user_id VARCHAR(30) PRIMARY KEY,
    password VARCHAR(10)
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS office (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(50),
    emp_dept VARCHAR(30),
    emp_salary FLOAT,
    emp_age INT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS em_performance (
    emp_id INT,
    emp_name VARCHAR(50),
    emp_dept VARCHAR(30),
    performance VARCHAR(20),
    work_experience INT
)
""")

# ================= FUNCTIONS =================

def register_employee():
    try:
        emp_id = int(input("Employee ID: "))
        name = input("Name: ")
        dept = input("Department: ")
        salary = float(input("Salary: "))
        age = int(input("Age: "))

        cur.execute(
            "INSERT INTO office VALUES (%s,%s,%s,%s,%s)",
            (emp_id, name, dept, salary, age)
        )
        conn.commit()
        print("Employee Registered Successfully")
    except:
        print("Error: Duplicate ID or Invalid Input")


def employee_details():
    cur.execute("SELECT * FROM office")
    rows = cur.fetchall()
    if rows:
        for r in rows:
            print(r)
    else:
        print("No records found")


def update_salary():
    name = input("Employee Name: ")
    cur.execute(
        "UPDATE office SET emp_salary = emp_salary * 1.10 WHERE emp_name=%s",
        (name,)
    )
    conn.commit()
    print("Salary Updated")


def employee_list():
    cur.execute("SELECT emp_name FROM office")
    rows = cur.fetchall()
    for r in rows:
        print(r[0])
    print("Total Employees:", len(rows))


def employee_count():
    cur.execute("SELECT COUNT(*) FROM office")
    print("Total Employees:", cur.fetchone()[0])


def salary_check():
    name = input("Employee Name: ")
    cur.execute("SELECT emp_salary FROM office WHERE emp_name=%s", (name,))
    r = cur.fetchone()
    if r:
        print("Salary:", r[0])
    else:
        print("Employee not found")


def delete_employee():
    emp_id = int(input("Employee ID to delete: "))
    cur.execute("DELETE FROM office WHERE emp_id=%s", (emp_id,))
    conn.commit()
    print("Employee Deleted")


def work_experience():
    emp_id = int(input("Employee ID: "))
    name = input("Name: ")
    dept = input("Department: ")
    performance = input("Performance: ")
    years = int(input("Experience (years): "))

    cur.execute(
        "INSERT INTO em_performance VALUES (%s,%s,%s,%s,%s)",
        (emp_id, name, dept, performance, years)
    )
    conn.commit()
    print("Performance Added")


def menu():
    while True:
        print("\n", time.ctime())
        print("===== EMPLOYEE MANAGEMENT SYSTEM =====")
        print("1. Register Employee")
        print("2. Employee Details")
        print("3. Update Salary")
        print("4. Employee List")
        print("5. Employee Count")
        print("6. Work Experience Entry")
        print("7. Salary Check")
        print("8. Delete Employee")
        print("9. Exit")

        ch = int(input("Enter choice: "))

        if ch == 1:
            register_employee()
        elif ch == 2:
            employee_details()
        elif ch == 3:
            update_salary()
        elif ch == 4:
            employee_list()
        elif ch == 5:
            employee_count()
        elif ch == 6:
            work_experience()
        elif ch == 7:
            salary_check()
        elif ch == 8:
            delete_employee()
        elif ch == 9:
            print("Thank you!")
            break
        else:
            print("Invalid choice")


# ================= LOGIN SYSTEM =================
print("===== EMPLOYEE MANAGEMENT SYSTEM =====")
print(dt.datetime.now())
print("1. Register")
print("2. Login")

ch = int(input("Enter choice: "))

if ch == 1:
    user = input("Username: ")
    pwd = input("Password: ")
    cur.execute("INSERT INTO log_id VALUES (%s,%s)", (user, pwd))
    conn.commit()
    print("User Registered Successfully")
    menu()

elif ch == 2:
    user = input("Username: ")
    pwd = input("Password: ")
    cur.execute(
        "SELECT * FROM log_id WHERE user_id=%s AND password=%s",
        (user, pwd)
    )
    if cur.fetchone():
        print("Login Successful")
        menu()
    else:
        print("Invalid Login")

else:
    print("Invalid choice")
