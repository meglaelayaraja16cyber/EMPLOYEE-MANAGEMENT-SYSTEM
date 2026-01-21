import mysql.connector
from mysql.connector import Error

# ---------- MySQL Connection ----------
def create_connection():
    try:
        connection = mysql.connector.connect(
            host='localhost',       # MySQL server host
            user='root',            # MySQL username
            password='SQL@123',# MySQL password
            database='ems_db'       # Database name
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print("Error while connecting to MySQL:", e)
        return None

# ---------- Employee Functions ----------
def add_employee():
    conn = create_connection()
    cursor = conn.cursor()
    name = input("Enter employee name: ")
    age = int(input("Enter age: "))
    dept = input("Enter department: ")
    role = input("Enter role: ")
    salary = float(input("Enter salary: "))
    query = "INSERT INTO employees (name, age, department, role, salary) VALUES (%s, %s, %s, %s, %s)"
    cursor.execute(query, (name, age, dept, role, salary))
    conn.commit()
    print("Employee added successfully!\n")
    cursor.close()
    conn.close()

def view_employee():
    conn = create_connection()
    cursor = conn.cursor()
    emp_id = int(input("Enter Employee ID to view: "))
    query = "SELECT * FROM employees WHERE id=%s"
    cursor.execute(query, (emp_id,))
    result = cursor.fetchone()
    if result:
        print(f"ID: {result[0]}, Name: {result[1]}, Age: {result[2]}, Dept: {result[3]}, Role: {result[4]}, Salary: {result[5]}")
    else:
        print("Employee not found!")
    cursor.close()
    conn.close()

def update_employee():
    conn = create_connection()
    cursor = conn.cursor()
    emp_id = int(input("Enter Employee ID to update: "))
    name = input("Enter new name: ")
    age = int(input("Enter new age: "))
    dept = input("Enter new department: ")
    role = input("Enter new role: ")
    salary = float(input("Enter new salary: "))
    query = """UPDATE employees 
               SET name=%s, age=%s, department=%s, role=%s, salary=%s
               WHERE id=%s"""
    cursor.execute(query, (name, age, dept, role, salary, emp_id))
    conn.commit()
    print("Employee updated successfully!\n")
    cursor.close()
    conn.close()

def delete_employee():
    conn = create_connection()
    cursor = conn.cursor()
    emp_id = int(input("Enter Employee ID to delete: "))
    query = "DELETE FROM employees WHERE id=%s"
    cursor.execute(query, (emp_id,))
    conn.commit()
    print("Employee deleted successfully!\n")
    cursor.close()
    conn.close()

def display_all_employees():
    conn = create_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM employees"
    cursor.execute(query)
    results = cursor.fetchall()
    print("\n--- All Employees ---")
    for row in results:
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Dept: {row[3]}, Role: {row[4]}, Salary: {row[5]}")
    cursor.close()
    conn.close()

# ---------- Main Menu ----------
def main_menu():
    while True:
        print("\n====== Employee Management System ======")
        print("1. Add Employee")
        print("2. View Employee")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Display All Employees")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employee()
        elif choice == '3':
            update_employee()
        elif choice == '4':
            delete_employee()
        elif choice == '5':
            display_all_employees()
        elif choice == '6':
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")

# ---------- Program Start ----------
if __name__ == "__main__":
    main_menu()
