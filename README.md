## Python Fundamentals Learning Task Tracker

### AI Support Ticket Management System - Project - Completed - 12/01/2026 (AI_Ticket_Mng/day_06.py)

#### How to Run the Program
```bash
cd AI_Ticket_Mng
python -c "from day_06 import main; main()"
```

#### Features Implemented

1. **Create Ticket**
   - **User Inputs:**
     - Customer name (validated letters only)
     - Contact email (lowercased, `@gmail.com` validated)
     - Problem description (validated minimum 5 characters with letters)
   - **Auto-Generated Fields:**
     - Ticket ID
     - Category
     - Priority
     - Status (`Open`)
     - Creation date

2. **Automatic Category Detection**
   Identifies ticket categories based on keywords in the description:

   | Keywords | Category |
   | :--- | :--- |
   | `payment`, `transaction`, `money` | Payment |
   | `login`, `password`, `account` | Account |
   | `bug`, `error`, `crash` | Technical |
   | `delivery`, `shipping`, `parcel` | Delivery |
   | Other keywords | General |

3. **Automatic Priority Detection**
   Identifies ticket priority based on keywords in the description:

   | Keywords | Priority |
   | :--- | :--- |
   | `urgent`, `critical`, `immediately`, `asap`, `emergency`, `immediate` | High |
   | `issue`, `problem`, `error` | Medium |
   | General query | Low |

4. **View All Tickets**
   Display all submitted tickets.

5. **Search Ticket**
   Search for a ticket using its Ticket ID.

6. **Filter Tickets**
   Filter tickets by:
   - Category
   - Priority
   - Status

7. **Update Ticket**
   Update ticket status:
   - `Open`
   - `In progress`
   - `Closed`

8. **Delete Ticket**
   Delete a ticket using its Ticket ID.

9. **Ticket Statistics**
   Display:
   - Total tickets
   - Open tickets
   - Resolved tickets
   - High-priority tickets
   - Category-wise ticket count


### Day 1 — Python Basics and Data Types - Completed - 11/24/2026 (day_01.py)
#### Implemented - 
1. Take a user's name and age and display them. 
2. Perform addition, subtraction, multiplication, and division on two numbers. 
3. Convert Celsius temperature to Fahrenheit. 
4. Check whether a number is even or odd.
5. Calculate the total and average of three subject marks. 
6. Calculate the area of a rectangle. 
7. Convert a given amount of money into different denominations. 


### Day 2 — Conditional Statements and Loops - Completed - 11/25/2026 (day_02.py)
#### Implemented - 
1. Check whether a number is positive, negative, or zero. 
2. Find the largest among three numbers. 
3. Calculate grades based on marks. 
4. Print even numbers from 1 to 100. 
5. Generate a multiplication table. 
6. Calculate the sum of numbers from 1 to N. 
7. Create a password verification system. 
8. Create a menu-driven calculator. 
9. Count the number of digits in a given number. 
10. Create a simple login system using predefined credentials. 

#### Mini Assignment 
Built a console-based calculator that supports: 
● Addition 
● Subtraction 
● Multiplication 
● Division  


### Day 3 — Data Structures and String Handling - Completed - 11/26/2026 (day_03.py)
#### Learned -
1. List
2. Tuple
3. Dictionary
4. String Manipulation

#### Implemented - 
1. Find the largest and smallest number in a list. 
2. Remove duplicate values from a list. 
3. Calculate the sum of all numbers in a list. 
4. Count the words in a sentence. 
5. Convert user input into lowercase. 
6. Create and update a user profile using a dictionary. 
7. Store information about five students using a list of dictionaries. 
8. Search for a specific item in a list. 
9. Count the frequency of words in a sentence. 
10. Filter data from a list based on a condition. 



### Day 4 — Functions and Code Organization - Completed - 11/27/2026 (day_04.py)
#### Learned -
1. random module
2. os module
3. datetime module
4. json module
5. functions

#### Implemented - 
1. Create a function to calculate the sum of two numbers. 
2. Create a function to check whether a number is even or odd. 
3. Create a function to calculate grades. 
4. Create a function to find the largest number in a list. 
5. Create a function to generate a unique ticket ID. 
6. Create a function to return the current date and time. 
7. Create a calculator using separate functions for each operation. 
8. Create a function to search for a user by ID. 




### Day 5 — Error Handling, File Handling, and JSON  - Completed - 11/30/2026 (day_05.py)
#### Learned -
1. Exception Handling 
2. File Handling
3. JSON Handling

#### Implemented -

Exception Handling -
1. Handle invalid number inputs. 
2. Handle division by zero. 
3. Handle missing dictionary keys. 
4. Handle invalid menu selections. 
5. Prevent the program from crashing due to invalid user input.

File Handling -
1. Write user information to a text file. 
2. Read information from a text file. 
3. Append new information to an existing file. 
4. Check whether a file exists. 5. Handle missing files. 

JSON Handling - 
1. Save a user profile in a JSON file. 
2. Read user profiles from a JSON file. 
3. Store a list of users in JSON. 
4. Add new data to an existing JSON file. 
5. Update existing records. 
6. Delete records from a JSON file. 
