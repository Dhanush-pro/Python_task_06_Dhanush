import os

FILE_NAME = "students.txt"

# -----------------------------
# File Handling Functions
# -----------------------------

def add_student():
    name = input("Enter Student Name: ")
    student_id = input("Enter Student ID: ")
    branch = input("Enter Branch: ")
    email = input("Enter Email: ")

    record = f"{student_id},{name},{branch},{email}\n"

    with open(FILE_NAME, "a") as file:
        file.write(record)

    print("Student Added Successfully!\n")


def view_students():
    if not os.path.exists(FILE_NAME):
        print("No records found.\n")
        return

    with open(FILE_NAME, "r") as file:
        records = file.readlines()

    if len(records) == 0:
        print("No records available.\n")
        return

    print("\n===== Student Records =====")
    for record in records:
        student_id, name, branch, email = record.strip().split(",")

        print(f"ID: {student_id}")
        print(f"Name: {name}")
        print(f"Branch: {branch}")
        print(f"Email: {email}")
        print("----------------------")


def search_student():
    keyword = input("Enter Student Name or ID: ")

    found = False

    if not os.path.exists(FILE_NAME):
        print("No records found.\n")
        return

    with open(FILE_NAME, "r") as file:
        for record in file:
            if keyword.lower() in record.lower():
                student_id, name, branch, email = record.strip().split(",")

                print("\nRecord Found")
                print("ID:", student_id)
                print("Name:", name)
                print("Branch:", branch)
                print("Email:", email)
                found = True

    if not found:
        print("Student Not Found")


def delete_student():
    student_id = input("Enter Student ID to Delete: ")

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    with open(FILE_NAME, "r") as file:
        records = file.readlines()

    with open(FILE_NAME, "w") as file:
        deleted = False

        for record in records:
            if not record.startswith(student_id + ","):
                file.write(record)
            else:
                deleted = True

    if deleted:
        print("Student Deleted Successfully!")
    else:
        print("Student Not Found")


# -----------------------------
# Security Assessment
# -----------------------------

security_scores = []


def security_assessment():
    score = 0

    mfa = input("Is MFA Enabled? (yes/no): ").lower()
    password_length = int(input("Password Length: "))
    updated = input("System Updated? (yes/no): ").lower()
    antivirus = input("Antivirus Installed? (yes/no): ").lower()

    if mfa == "yes":
        score += 25

    if password_length >= 12:
        score += 25

    if updated == "yes":
        score += 25

    if antivirus == "yes":
        score += 25

    security_scores.append(score)

    print("\nSecurity Score:", score, "/100")

    if score >= 90:
        print("Status: Excellent")
    elif score >= 70:
        print("Status: Good")
    elif score >= 50:
        print("Status: Moderate")
    else:
        print("Status: Poor")


# -----------------------------
# Report Generator
# -----------------------------

def generate_report():
    total_students = 0

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            total_students = len(file.readlines())

    print("\n===== REPORT =====")
    print("Total Students:", total_students)

    if len(security_scores) > 0:
        average = sum(security_scores) / len(security_scores)

        print("Security Scores:", security_scores)
        print("Average Security Score:", round(average, 2))

        poor = 0

        for score in security_scores:
            if score < 50:
                poor += 1

        print("Students with Poor Security Ratings:", poor)

    else:
        print("No Security Assessments Available")


# -----------------------------
# Cyber Security Feature 1
# Password Strength Checker
# -----------------------------

def password_strength_checker():
    password = input("Enter Password: ")

    if len(password) >= 12:
        print("Strong Password")
    elif len(password) >= 8:
        print("Medium Password")
    else:
        print("Weak Password")


# -----------------------------
# Cyber Security Feature 2
# Username Generator
# -----------------------------

def username_generator():
    first = input("First Name: ").lower()
    last = input("Last Name: ").lower()
    year = input("Birth Year: ")

    print("\nSuggested Usernames")
    print(first + last + year)
    print(first[0] + "." + last)
    print(last + "_" + first)
    print(first + "_" + last)
    print(last + year[-2:])


# -----------------------------
# Cyber Security Feature 3
# Login Validation
# -----------------------------

def login_validation():
    username = "admin"
    password = "admin123"

    u = input("Username: ")
    p = input("Password: ")

    if u == username and p == password:
        print("Login Successful")
    else:
        print("Invalid Credentials")


# -----------------------------
# Main Menu
# -----------------------------

while True:

    print("\n==========================")
    print(" Student Security Manager ")
    print("==========================")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Security Assessment")
    print("6. Generate Report")
    print("7. Password Strength Checker")
    print("8. Username Generator")
    print("9. Login Validation")
    print("10. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        security_assessment()

    elif choice == "6":
        generate_report()

    elif choice == "7":
        password_strength_checker()

    elif choice == "8":
        username_generator()

    elif choice == "9":
        login_validation()

    elif choice == "10":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")S