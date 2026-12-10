Instructions for Students:
Open VS Code and create a new file named checkout_calculator.py.
Complete each step below in order within that single file.
Run your code using the terminal (python checkout_calculator.py) to test your work.
Add brief comments (#) above each section explaining what your code does.
Part 1: Variables and Data Types
Create variables to store the store's static information using appropriate data types:
store_name: Store the name of your shop (String).
tax_rate: Store a sales tax of 8% as a decimal, 0.08 (Float).
free_bag_limit: Store the minimum number of items (3) required to get a free reusable bag (Integer).
is_store_open: Store whether the store is currently open, True (Boolean).
Part 2: User Input and Type Conversion
Use the input() function to gather information from the shopper, then convert the inputs into the correct data types for math:
Ask for the customer's first_name (keep as a String).
Ask for the item_price and convert it to a float.
Ask for the quantity of items purchased and convert it to an integer.
Ask if the customer is a loyalty member ("yes" or "no") and store it in member_status.
Part 3: Arithmetic Operators
Calculate the transaction totals using Python arithmetic operators (*, +, -):
Calculate subtotal (item_price multiplied by quantity).
Calculate tax_amount (subtotal multiplied by tax_rate).
Calculate total_cost (subtotal plus tax_amount).


Part 4: Comparison and Logical Operators
Use comparison (>=, ==) and logical (and, or) operators to determine customer perks (these should evaluate to True or False):
gets_free_bag: True if quantity is greater than or equal to free_bag_limit.
is_member: True if member_status equals "yes" (hint: use .lower() on the input so "YES" also works).
gets_discount: True if the customer is_member and the subtotal is greater than or equal to 20.0.
Part 5: Multi-Operator Expressions and Output
Create a final expression for final_total: subtract a $5.00 discount from total_cost if gets_discount is True. (Hint: In Python, True acts as 1 and False acts as 0 in math, so you can write total_cost - (5.0 * gets_discount)).
Print a clean, readable receipt displaying the store_name, first_name, final_total (rounded to 2 decimal places using round()), gets_free_bag, and gets_discount.

Part 6: Cash Payment & Change Calculation (Arithmetic & Multi-Operator Expressions)
Now that the customer has their final_total, accept their cash payment and calculate their change:
Ask the customer for the cash_tendered using input() and convert it to a float.
Create a boolean variable is_payment_enough using a comparison operator to check if cash_tendered is greater than or equal to round(final_total, 2).
Calculate change_due using an arithmetic expression: subtract round(final_total, 2) from cash_tendered.
Print is_payment_enough and change_due (rounded to 2 decimal places) at the bottom of the receipt.


Part 7: Inventory Update & Store Status Check (Dictionaries, Compound Math & Logic)
Update the store's inventory and check if the store is ready for the next customer:
Create a variable starting_stock set to 50 (Integer).
Calculate remaining_stock by subtracting quantity from starting_stock.
Create a boolean variable needs_restock that evaluates to True if remaining_stock is less than 10 or remaining_stock equals 0.
Create a boolean variable ready_for_next_customer that evaluates to True if is_store_open (or store_config["is_store_open"]) is True and remaining_stock is greater than 0.
Print a brief Manager Summary below the receipt showing remaining_stock, needs_restock, and ready_for_next_customer.
Object-Oriented Programming
Part 8: Create an account and take the quiz at Real Python (realpython.com)

Link: https://realpython.com/quizzes/python3-object-oriented-programming/

Part 9:
Write a Python class Restaurant with attributes like menu_items, book_table, and customer_orders, and methods like add_item_to_menu, book_tables, and customer_order.
Perform the following tasks now:
Now add items to the menu.
Make table reservations.
Take customer orders.
Print the menu.
Print table reservations.
Print customer orders.
Note: Use dictionaries and lists to store the data. 

Part 10:
Write a Python class Inventory with attributes like item_id, item_name, stock_count, and price, and methods like add_item, update_item, and check_item_details.
Use a dictionary to store the item details, where the key is the item_id and the value is a dictionary containing the item_name, stock_count, and price.


Part 11:
Scenario: 
Your university's registrar office is moving away from messy spreadsheets and needs a lightweight, command-line Student Management System built in Python. Your task is to design and implement this system using Object-Oriented Programming (OOP) principles so that student records, course enrollments, and grade calculations are clean, modular, and protected against invalid data.
Core Requirements
You must design and implement three interacting classes:
Student Class
Store a unique student_id (string), name (string), and a private dictionary _grades mapping course codes to numeric scores.
Implement add_grade(course_code, score) with validation so scores below 0 or above 100 raise a ValueError.
Implement get_average() to return the student's mean score across all courses (return 0.0 if no grades exist).
Implement __repr__() to return a formatted summary (e.g., "ID: S101 | Alice Kimani | GPA Avg: 84.5%").
Course Class
Store course_code (string), title (string), and a list of enrolled_students (storing Student objects, not just names).
Implement enroll_student(student) to add a Student instance to the course, preventing duplicate enrollments.
Implement get_class_average() to compute the average grade of all enrolled students for that specific course.
StudentManager Class
Manage collections of Student and Course objects (using dictionaries keyed by ID/code for fast lookup).
Implement methods to add a new student, create a new course, enroll a student in a course, record a grade, and retrieve the highest-performing student overall.
Interactive CLI Interface
Provide a text-based menu loop allowing a user to interact with StudentManager to perform all operations above and exit cleanly.
