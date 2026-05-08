# Student Management System

students = []

# Add Student
def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    student = {
        "Roll": roll,
        "Name": name,
        "Age": age,
        "Course": course
    }

    students.append(student)
    print("Student added successfully!\n")


# View Students
def view_students():
    if len(students) == 0:
        print("No student records found.\n")
    else:
        print("\nStudent Records:")
        for student in students:
            print(student)
        print()


# Search Student
def search_student():
    roll = input("Enter Roll Number to search: ")

    for student in students:
        if student["Roll"] == roll:
            print("Student Found:")
            print(student)
            return

    print("Student not found.\n")


# Update Student
def update_student():
    roll = input("Enter Roll Number to update: ")

    for student in students:
        if student["Roll"] == roll:
            student["Name"] = input("Enter New Name: ")
            student["Age"] = input("Enter New Age: ")
            student["Course"] = input("Enter New Course: ")

            print("Student updated successfully!\n")
            return

    print("Student not found.\n")


# Delete Student
def delete_student():
    roll = input("Enter Roll Number to delete: ")

    for student in students:
        if student["Roll"] == roll:
            students.remove(student)
            print("Student deleted successfully!\n")
            return

    print("Student not found.\n")


# Main Menu
while True:
    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Exiting program...")
        break

    else:
        print("Invalid choice!\n")