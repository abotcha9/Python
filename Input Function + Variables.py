# Input Function + Variables
# CODING LANGUAGE: Python

input("What is your name? ")
input("How old are you? ")

# String Concatenation
print("\n")
print("Hello " + input("What is your name ") + "!")

# Variables included
name = "Aneesh"
print(name)

name = "Aaryansh"
print(name)

print(name) 
# ^-- By printing name again, we have already changed what is stored in the name variable from Aneesh --> Aaryansh


print("\n")


# We can use the len() function to calculate the number of characters in a string
product = "Iphone"
print(len(product))

# We can use multiple functions in 1 line of code as shown
print(len(input("What is your name"))) 

# These next lines of code is doing the same job as the 1 line of code with multiple functions but this includes variables
# The lines of code below looks a lot more neater and readable than the 1 line above
print("\n")
username = input("What is your name")
length = len(username)
print(length)