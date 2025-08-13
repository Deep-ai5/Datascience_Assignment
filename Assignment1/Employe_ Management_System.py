employees = {
    101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000},
    102: {'name': 'Amit', 'age': 32, 'department': 'Finance', 'salary': 60000},
    103: {'name': 'Priya', 'age': 29, 'department': 'IT', 'salary': 75000},
    104: {'name': 'Rohit', 'age': 35, 'department': 'Marketing', 'salary': 55000},
    105: {'name': 'Sneha', 'age': 26, 'department': 'HR', 'salary': 52000},
    106: {'name': 'Vikas', 'age': 31, 'department': 'Finance', 'salary': 61000},
    107: {'name': 'Neha', 'age': 28, 'department': 'IT', 'salary': 77000},
    108: {'name': 'Manish', 'age': 33, 'department': 'Marketing', 'salary': 58000},
    109: {'name': 'Divya', 'age': 30, 'department': 'HR', 'salary': 53000},
    110: {'name': 'Karan', 'age': 34, 'department': 'Finance', 'salary': 62000}
}

def add_employee():
    try:
        emp_id = int(input("Enter Employee ID: "))
        if emp_id in employees:
            print("Employee ID already exists. Please use a unique ID.")
            return
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        department = input("Enter Department: ")
        salary = int(input("Enter Salary: "))
        employees[emp_id] = {'name': name, 'age': age, 'department': department, 'salary': salary}
        print("Employee added successfully.")
    except ValueError:
        print("Invalid input. Please enter correct values.")

def view_employees():
    if not employees:
        print("No employees available.")
        return
    print("{:<8} {:<10} {:<5} {:<12} {:<8}".format("Emp_ID", "Name", "Age", "Department", "Salary"))
    print("-" * 45)
    for emp_id, info in employees.items():
        print("{:<8} {:<10} {:<5} {:<12} {:<8}".format(
            emp_id, info['name'], info['age'], info['department'], info['salary']
        ))

def search_employee():
    try:
        emp_id = int(input("Enter Employee ID to search: "))
        if emp_id in employees:
            info = employees[emp_id]
            print("Emp_ID:", emp_id)
            print("Name:", info['name'])
            print("Age:", info['age'])
            print("Department:", info['department'])
            print("Salary:", info['salary'])
        else:
            print("Employee not found.")
    except ValueError:
        print("Invalid input. Please enter a valid Employee ID.")

def exit_program():
    print("Thank you for using the Employee Management System.")
    exit()

def main_menu():
    while True:
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search for Employee")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employees()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            exit_program()
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()