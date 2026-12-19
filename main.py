
import json
import os

FILE_NAME = "students.json"


# Load students from JSON file
def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    return []


students = load_students()


# Save students to JSON file
def save_students():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# Add new student
def add_student():
    try:
        roll_no = input("Enter Roll Number: ")

        for student in students:
            if student["roll_no"] == roll_no:
                print("Roll number already exists!")
                return

        name = input("Enter Student Name: ")
        branch = input("Enter Branch: ")

        python = int(input("Enter Python Marks: "))
        sql = int(input("Enter SQL Marks: "))
        excel = int(input("Enter Excel Marks: "))
        powerbi = int(input("Enter Power BI Marks: "))

        marks = [python, sql, excel, powerbi]

        if any(mark < 0 or mark > 100 for mark in marks):
            print("Marks must be between 0 and 100!")
            return

        student = {
            "roll_no": roll_no,
            "Name": name,
            "Branch": branch,
            "Python": python,
            "SQL": sql,
            "Excel": excel,
            "PowerBi": powerbi
        }

        students.append(student)
        save_students()

        print("\nStudent added successfully!")

    except ValueError:
        print("Please enter valid numeric marks!")


# Calculate total marks
def total_marks(student):
    return (
        student["Python"]
        + student["SQL"]
        + student["Excel"]
        + student["PowerBi"]
    )


# Calculate average marks
def average(student):
    return total_marks(student) / 4


# Calculate percentage
def percentage(student):
    return (total_marks(student) / 400) * 100


# Check pass or fail
def check_result(student):
    if (
        student["Python"] >= 40
        and student["SQL"] >= 40
        and student["Excel"] >= 40
        and student["PowerBi"] >= 40
    ):
        return "PASS"
    else:
        return "FAIL"


# Calculate grade
def grade(student):
    percent = percentage(student)

    if percent >= 90:
        return "A+"
    elif percent >= 80:
        return "A"
    elif percent >= 70:
        return "B+"
    elif percent >= 60:
        return "B"
    elif percent >= 50:
        return "C"
    elif percent >= 40:
        return "D"
    else:
        return "F"


# Display one student record
def display_student(student):
    print("\n------------------------------")
    print("Roll Number:", student["roll_no"])
    print("Name:", student["Name"])
    print("Branch:", student["Branch"])
    print("Python:", student["Python"])
    print("SQL:", student["SQL"])
    print("Excel:", student["Excel"])
    print("Power BI:", student["PowerBi"])
    print("Total Marks:", total_marks(student))
    print("Average:", average(student))
    print("Percentage:", round(percentage(student), 2), "%")
    print("Result:", check_result(student))
    print("Grade:", grade(student))
    print("------------------------------")


# View all students
def view_students():
    if not students:
        print("\nNo student records found!")
        return

    for student in students:
        display_student(student)


# Search student by roll number
def search_student():
    roll_no = input("Enter Roll Number to Search: ")

    for student in students:
        if student["roll_no"] == roll_no:
            print("\nStudent Found!")
            display_student(student)
            return

    print("Student not found!")


# Find topper
def find_topper():
    if not students:
        print("\nNo student records available!")
        return

    topper = students[0]

    for student in students:
        if total_marks(student) > total_marks(topper):
            topper = student

    print("\nTopper Student:")
    display_student(topper)


# Main menu
def main_menu():
    while True:
        print("\n===== STUDENT PERFORMANCE RECORD =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Find Topper")
        print("5. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            find_topper()

        elif choice == "5":
            print("\nThank you for using Student Performance Record!")
            break

        else:
            print("Invalid choice! Please try again.")


# Run the project
if __name__ == "__main__":
    main_menu()
