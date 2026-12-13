
# Student Grades Management System

students = {
    "Rahul": "A",
    "Priya": "B",
    "Amit": "C"
}

while True:
    print("\n--- Student Grades Management ---")
    print("1. Add New Student")
    print("2. Update Student Grade")
    print("3. Display All Student Grades")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")

        if name in students:
            print("Student already exists!")
        else:
            grade = input("Enter student grade: ")
            students[name] = grade
            print("Student added successfully!")

    elif choice == "2":
        name = input("Enter student name to update: ")

        if name in students:
            grade = input("Enter new grade: ")
            students[name] = grade
            print("Grade updated successfully!")
        else:
            print("Student not found!")

    elif choice == "3":
        print("\n--- All Student Grades ---")

        if students:
            for name, grade in students.items():
                print(name, ":", grade)
        else:
            print("No student records found!")

    elif choice == "4":
        print("Exiting program. Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")
