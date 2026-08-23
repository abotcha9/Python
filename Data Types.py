# Data Types
# CODING LANGUAGE: Python


# Subscripting:
# -------------

# This gives us the first character because we put 0 in square brackets
# We start counting from 0, not 1.

print("Hello World" [0]) # This prints out the letter H
print("Hello World" [7]) # This prints out the letter o

# Negatives can also be used to give us the letters from backwards
# We start counting from -1 because 0 is already being used for the first letter

print("Hello World" [-1]) # This prints out the letter d
print("Hello World" [-3]) # This prints out the letter r

# DATA TYPES SECTION
# ------------------

# String: ANYTHING enclosed within double quotations ""
print("12345")
print("Aneesh Botcha")

# Integer: Whole numbers and aren't enclosed within double quotations, if they are then they'd become strings
print(123)
print(123_456_789) # Underscores are interpretted as commas in Python for big numbers

# Float: Numbers with a decimal point and aren't enclosed within double quotations, if they are then they'd become strings
print(3.14)

# Boolean: Only 2 values - True or False
# No quotation marks for these or they'd be classified as strings

print(True)
print(False)


# Data Type Checking
# ------------------

# To check a data type, we just need use the type function and write type() and enclose the data in the brackets for any data type
# However, to display the type of data it is, we need to enclose ALL of that in the print function

print(type("Hello World")) # String - prints out <class 'str'>
print(type(123)) # Integer  prints out <class 'int'>
print(type(3.14)) # Float - prints out <class 'float'>
print(type(True)) # Boolean - prints out <class 'bool'>


# Data Type Conversion/Casting
# ----------------------------

# We can change some data types to integers like some strings and all floats using the int function as shown below
# However for strings we can only do that to numbers enclosed within double quotes, not any letters

print(int("12345")) # Prints out 12345 as an integer
print(int(1345.6)) # Prints out 1345 as an integer chopping off all the digits after the decimal point


# We can change some data types to integers like some strings and all integers using the float function as shown below
# However for strings we can only do that to numbers enclosed within double quotes, not any letters

print(float("12345")) # Prints out 12345.0 as a flaot
print(float(13579)) # Prints out 13579.0 as a float


# We can change all data types to strings using the str function

print(str(12345)) # Initially an integer, and is converted to "12345" as a string
print(str(13579.0)) # Initially a float, and is converted to "13579.0" as a string
print(str(True)) # Initially a boolean, and is converted to "True" as a string
print(str(False)) # Initially a boolean, and is converted to "False" as a string
