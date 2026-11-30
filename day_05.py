# valueError Exception 
# happens when a value has correct type but an inappropriate value
age = int("hello")

# typeError Exception
a = 5 + "hello"

# keyError Exception
# happens when we try to access a key that does not exist in a dictionary
my_dict = {"name": "John", "age": 30}
print(my_dict["gender"])

# indexError Exception
# fileNotFoundError Exception - happens when we try to open a file that does not exist
file = open("non_existent_file.txt", "r") # the r here means read mode


try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Invalid input!")

else:                                           #executes only try block executes without any exception 
    print(f"Your number is {number}")

finally:
    print("Program execution completed.")


file = open("filename.txt", "mode") # "r" for read, "w" for write, "a" for append to last

file = open("student.txt", "w") # if the file does not exist, it will create a new file with the given name, it removes the previous content of the file if it already exists

file.write("Name: Azmaeen\n")
file.write("Age: 22\n")

file.close()


file = open("student.txt", "r") # read(), readline(), readlines()

content = file.read() # reads the entire content of the file and returns it as a string
line = file.readline() # reads a single line from the file and returns it as a string
lines = file.readlines() # reads all the lines from the file and returns them as a list of strings

print(content)

file.close()



file = open("student.txt", "a") # appends the content to the end of the file without removing the previous content

file.write("Department: CSE\n")

file.close()


# with open() - auto closes the file after the block of code is executed, even if an exception occurs
with open("student.txt", "r") as file:
    content = file.read()
    print(content)


# checking if a file exists or not
import os

if os.path.exists("student.txt"): # returns True if the file exists, False otherwise
    print("File exists")


#modern alternative = pathlib module
from pathlib import Path

file_path = Path("student.txt")
if file_path.exists():
    print("File exists")


# handling fileNotFoundError Exception

try:
    with open("unknown.txt", "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("File not found!")


# four important functions for json module - dump(), dumps(), load(), loads()

import json

json_data = '{"name": "John", "age": 30, "city": "New York"}'

# converting json string to python dictionary
python_dict = json.loads(json_data)

# converting python dictionary to json string
json_string = json.dumps(python_dict, indent=4) # indent=4 makes the json string more readable

# writing python dictionary to a json file
with open("data.json", "w") as file:
    json.dump(python_dict, file, indent=4) # indent=4 makes the json file more readable


# reading json file and converting it to python dictionary
with open("data.json", "r") as file:
    data = json.load(file)
    print(data)


students = [
    {"id": 1, "name": "Azmaeen", "department": "CSE"},
    {"id": 2, "name": "Rahim", "department": "EEE"},
    {"id": 3, "name": "Karim", "department": "BBA"}
]

# storing list of dictionaries to a json file
with open("students.json", "w") as file:
    json.dump(students, file, indent=4)


#reading and displaying the list of dictionaries from the json file
with open("students.json", "r") as file:
    students_data = json.load(file)

for student in students_data:
    print(f"ID: {student['id']}, Name: {student['name']}, Department: {student['department']}")

#updating a specific student's department in the json file
student_id_to_update = 2
with open("students.json", "r") as file:
    students_data = json.load(file)

for student in students_data:
    if student["id"] == student_id_to_update:
        student["department"] = "CSE"  # updating the department

with open("students.json", "w") as file:
    json.dump(students_data, file, indent=4)


# to delete a specific student from the json file
student_id_to_delete = 3
with open("students.json", "r") as file:
    students_data = json.load(file)

students_data = [
    student for student in students_data if student["id"] != student_id_to_delete
]