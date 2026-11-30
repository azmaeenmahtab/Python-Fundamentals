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