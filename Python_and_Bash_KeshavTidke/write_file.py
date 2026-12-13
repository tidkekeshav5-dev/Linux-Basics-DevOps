
# Program to Write Content into a File

file = open("student_data.txt", "w")

file.write("Python and Bash DevOps Assignment\n")
file.write("Name: Keshav Tidke\n")
file.write("Task 3: Writing Data into a File\n")
file.write("Python is easy to learn and use.\n")

file.close()

print("Data written to the file successfully!")
