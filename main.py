import json
import os

FILE_NAME = "employees.json"


def load_employees():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_employees(employees):
    with open(FILE_NAME, "w") as file:
        json.dump(employees, file, indent=4)


employees = load_employees()


def add_employee():

    print("\n=== Add Employee ===")

    employee_id = input("Employee ID: ")
    name = input("Employee Name: ")
    department = input("Department: ")
    salary = float(input("Salary: "))

    for employee in employees:
        if employee["id"] == employee_id:
            print("Employee ID already exists.")
            return

    employees.append({
        "id": employee_id,
        "name": name,
        "department": department,
        "salary": salary
    })

    save_employees(employees)

    print("Employee added successfully.")


def view_employees():

    print("\n=== Employee List ===")

    if not employees:
        print("No employees found.")
        return

    for employee in employees:
        print("-" * 35)
        print(f"ID         : {employee['id']}")
        print(f"Name       : {employee['name']}")
        print(f"Department : {employee['department']}")
        print(f"Salary     : ${employee['salary']}")


def search_employee():

    print("\n=== Search Employee ===")

    employee_id = input("Enter Employee ID: ")

    for employee in employees:

        if employee["id"] == employee_id:

            print("-" * 35)
            print(f"ID         : {employee['id']}")
            print(f"Name       : {employee['name']}")
            print(f"Department : {employee['department']}")
            print(f"Salary     : ${employee['salary']}")
            return

    print("Employee not found.")


def update_employee():

    print("\n=== Update Employee ===")

    employee_id = input("Enter Employee ID: ")

    for employee in employees:

        if employee["id"] == employee_id:

            employee["name"] = input("New Name: ")
            employee["department"] = input("New Department: ")
            employee["salary"] = float(input("New Salary: "))

            save_employees(employees)

            print("Employee updated successfully.")
            return

    print("Employee not found.")


def delete_employee():

    print("\n=== Delete Employee ===")

    employee_id = input("Enter Employee ID: ")

    for employee in employees:

        if employee["id"] == employee_id:

            employees.remove(employee)

            save_employees(employees)

            print("Employee deleted successfully.")
            return

    print("Employee not found.")


while True:

    print("\n" + "=" * 40)
    print("  EMPLOYEE MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_employee()

    elif choice == "2":
        view_employees()

    elif choice == "3":
        search_employee()

    elif choice == "4":
        update_employee()

    elif choice == "5":
        delete_employee()

    elif choice == "6":
        print("Thank you for using Employee Management System.")
        break

    else:
        print("Invalid choice. Please try again.")
