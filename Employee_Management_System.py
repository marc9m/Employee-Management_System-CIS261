
#CIS261
#Marcello Martinez
#Week 9 Employee Management System
#Phase 4
from datetime import datetime

class Employee:
    def __init__(self, first_name, last_name, employee_id, hours, rate, record_date_str=None):
        self.first_name = first_name
        self.last_name = last_name
        self.employee_id = employee_id
        self.hours = hours
        self.rate = rate
        if record_date_str is None:
            self.record_date = datetime.now()
        else:
            self.record_date = datetime.strptime(record_date_str, "%Y-%m-%d")
        self.gross_pay = 0.0
        self.deductions = 0.0
        self.net_pay = 0.0
        self.calculate_gross_pay()
        self.calculate_deductions()
        self.calculate_net_pay()

    #function for calculating gross pay
    def calculate_gross_pay(self):
        if self.hours > 40:
            regular_pay = 40 * self.rate
            overtime_pay = (self.hours - 40) * self.rate * 1.5
            self.gross_pay = regular_pay + overtime_pay
        else:
            self.gross_pay = self.hours * self.rate

    #function for calculating deductions
    def calculate_deductions(self):
        self.deductions = self.gross_pay * 0.25

    #function for calculating net pay
    def calculate_net_pay(self):
        self.net_pay = self.gross_pay - self.deductions

    def worked_overtime(self):
        return self.hours > 40

    def is_high_earner(self, minimum=1000):
        return self.gross_pay >= minimum

    def to_file_string(self):
        date_string = self.record_date.strftime("%Y-%m-%d")
        return f"{self.first_name}|{self.last_name}|{self.employee_id}|{self.hours}|{self.rate}|{self.gross_pay}|{self.deductions}|{self.net_pay}|{date_string}"

    #function for displaying employee record
    def __str__(self):
        return (f"Employee Name: {self.first_name} {self.last_name}\n"
                f"Employee ID: {self.employee_id}\n"
                f"Hours Worked: {self.hours:.1f}\n"
                f"Hourly Rate: ${self.rate:,.2f}\n"
                f"Gross Pay: ${self.gross_pay:,.2f}\n"
                f"Deductions: ${self.deductions:,.2f}\n"
                f"Net Pay: ${self.net_pay:,.2f}\n"
                f"Date: {self.record_date.strftime('%Y-%m-%d')}")

class HRUser:
    def __init__(self, username, password, role, full_name):
        self.username = username
        self.password = password
        self.role = role
        self.full_name = full_name

#function for employee name input
def get_employee_name():
    first_name = input("Enter first name (or ESC to finish): ")
    if first_name.upper() == "ESC":
        return "ESC", ""
    last_name = input("Enter last name: ")
    return first_name, last_name

#function for employee ID input
def get_employee_id():
    employee_id = input("Enter employee ID: ")
    return employee_id

#function for hours worked input
def get_hours_worked():
    hours = float(input("Enter hours worked: "))
    return hours

#function for hourly rate input
def get_hourly_rate():
    rate = float(input("Enter hourly rate: "))
    return rate

#function for displaying summary
def display_summary(total_employees, total_gross, total_deductions, total_net, average_gross, highest_gross, lowest_gross):
    print("\n" + "=" * 50)
    print("EMPLOYEE PAYROLL SUMMARY")
    print("=" * 50)
    print(f"Total Employees Processed: {total_employees}")
    print(f"Total Gross Pay: ${total_gross:,.2f}")
    print(f"Total Deductions: ${total_deductions:,.2f}")
    print(f"Total Net Pay: ${total_net:,.2f}")
    print(f"Average Gross Pay: ${average_gross:,.2f}")
    print(f"Highest Gross Pay: ${highest_gross:,.2f}")
    print(f"Lowest Gross Pay: ${lowest_gross:,.2f}")
    print("=" * 50)

def create_default_users():
    return [
        HRUser("hrmanager", "hr2024", "HR Manager", "Admin User"),
        HRUser("hrstaff", "staff123", "HR Staff", "Staff User")
    ]

def display_login_screen():
    print("=" * 50)
    print("EMPLOYEE MANAGEMENT SYSTEM - HR LOGIN")
    print("=" * 50)

def authenticate_user(users, username, password):
    for user in users:
        if user.username == username and user.password == password:
            return user
    return None

def display_access_granted(username, role):
    print(f"Access granted for {username} ({role}).")
    if role == "HR Manager":
        print("Permissions: Process Employee Records, View Reports, Manage User Accounts")
    else:
        print("Permissions: View Reports only")

def display_access_denied():
    print("Access denied. Invalid username or password.")

def add_new_user(users):
    username = input("Enter new username: ")
    password = input("Enter new password: ")
    role = input("Enter role (HR Manager or HR Staff): ")
    if role != "HR Manager" and role != "HR Staff":
        print("Invalid role. User not added.")
        return
    full_name = input("Enter full name: ")
    users.append(HRUser(username, password, role, full_name))
    print(f"User {username} added successfully.")

def display_all_users(users):
    print("\n" + "=" * 50)
    print("ALL HR USERS")
    print("=" * 50)
    for user in users:
        print(f"Username: {user.username}")
        print(f"Role: {user.role}")
        print(f"Full Name: {user.full_name}")
        print("-" * 50)

def save_users_to_file(users, filename):
    try:
        with open(filename, 'w') as file:
            for user in users:
                file.write(f"{user.username}|{user.password}|{user.role}|{user.full_name}\n")
        print(f"Saved {len(users)} HR user(s) to {filename}")
    except Exception as e:
        print(f"Error saving users: {e}")

def load_users_from_file(filename):
    users = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                parts = line.strip().split('|')
                if len(parts) == 4:
                    users.append(HRUser(parts[0], parts[1], parts[2], parts[3]))
    except FileNotFoundError:
        users = create_default_users()
    except Exception as e:
        print(f"Error loading users: {e}")
    return users

def display_user_management_menu():
    print("\nUSER MANAGEMENT MENU")
    print("1. Add New User")
    print("2. View All Users")
    print("3. Return to Main Menu")

def manage_user_accounts(users, users_filename):
    while True:
        display_user_management_menu()
        choice = input("Enter choice: ")
        if choice == "1":
            add_new_user(users)
            save_users_to_file(users, users_filename)
        elif choice == "2":
            display_all_users(users)
        elif choice == "3":
            break
        else:
            print("Invalid menu choice.")

def display_menu(role):
    print("\n" + "=" * 50)
    print(f"MAIN MENU - {role}")
    print("=" * 50)
    if role == "HR Manager":
        print("1. Process Employee Records")
        print("2. View Reports")
        print("3. Manage User Accounts")
        print("4. Exit")
    else:
        print("1. View Reports")
        print("2. Exit")

def get_menu_choice():
    return input("Enter menu choice: ")

def save_records_to_file(employee_records, filename):
    try:
        with open(filename, 'w') as file:
            for employee in employee_records:
                file.write(employee.to_file_string() + "\n")
        print(f"Saved {len(employee_records)} employee record(s) to {filename}")
    except Exception as e:
        print(f"Error saving employee records: {e}")

def load_records_from_file(filename):
    employee_records = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                parts = line.strip().split('|')
                if len(parts) == 9:
                    employee = Employee(parts[0], parts[1], parts[2], float(parts[3]), float(parts[4]), parts[8])
                    employee_records.append(employee)
    except FileNotFoundError:
        print("No previous employee records found.")
    except Exception as e:
        print(f"Error loading employee records: {e}")
    return employee_records

def process_employee_records(filename):
    employee_records = load_records_from_file(filename)
    while True:
        first_name, last_name = get_employee_name()
        if first_name.upper() == "ESC":
            break
        employee_id = get_employee_id()
        hours = get_hours_worked()
        rate = get_hourly_rate()
        employee = Employee(first_name, last_name, employee_id, hours, rate)
        employee_records.append(employee)
        print("\n" + "=" * 50)
        print("EMPLOYEE PAYROLL RECORD")
        print("=" * 50)
        print(employee)
    save_records_to_file(employee_records, filename)

def view_reports(filename):
    employee_records = load_records_from_file(filename)
    generate_report(employee_records)

def generate_report(employee_records):
    if len(employee_records) == 0:
        print("No employee records found.")
        return
    print("\n" + "=" * 50)
    print("ALL EMPLOYEE RECORDS")
    print("=" * 50)
    for i, employee in enumerate(employee_records, 1):
        print(f"\nEmployee Record #{i}")
        print(employee)
    gross_pays = [employee.gross_pay for employee in employee_records]
    total_gross = sum(gross_pays)
    average_gross = sum(gross_pays) / len(gross_pays)
    highest_gross = max(gross_pays)
    lowest_gross = min(gross_pays)
    total_deductions = sum([employee.deductions for employee in employee_records])
    total_net = sum([employee.net_pay for employee in employee_records])
    display_summary(len(employee_records), total_gross, total_deductions, total_net, average_gross, highest_gross, lowest_gross)
    overtime_count = sum([1 for employee in employee_records if employee.worked_overtime()])
    high_earner_count = sum([1 for employee in employee_records if employee.is_high_earner()])
    print(f"Overtime Employees: {overtime_count}")
    print(f"High Earners ($1,000 or More): {high_earner_count}")

#Main Function to connect all defined functions
def main():
    employees_filename = "employee_records.txt"
    users_filename = "hr_users.txt"
    users = load_users_from_file(users_filename)
    display_login_screen()
    username = input("Enter username: ")
    password = input("Enter password: ")
    current_user = authenticate_user(users, username, password)
    if current_user is None:
        display_access_denied()
        return
    display_access_granted(current_user.username, current_user.role)
    while True:
        display_menu(current_user.role)
        choice = get_menu_choice()
        if current_user.role == "HR Manager":
            if choice == "1":
                process_employee_records(employees_filename)
            elif choice == "2":
                view_reports(employees_filename)
            elif choice == "3":
                manage_user_accounts(users, users_filename)
            elif choice == "4":
                break
            else:
                print("Invalid menu choice.")
        else:
            if choice == "1":
                view_reports(employees_filename)
            elif choice == "2":
                break
            else:
                print("Invalid menu choice.")
    save_users_to_file(users, users_filename)

main()
