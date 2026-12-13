
# Program to Read Content from a File

file = open("student_data.txt", "r")

content = file.read()

print("----- File Content -----")
print(content)

file.close()

print("File reading completed successfully!")
