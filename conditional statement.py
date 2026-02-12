#conditional statements
#"""
#If statement--specifies a block of code to be executed if a given condition
m = 10

if m < 20:
    print(f"{m} is less than 20")

# Example of if...else
age = 12
if age >= 18:
    print("YOU ARE AN ADULT")
else:
    print("YOU ARE A MINOR")

#get user input and check if they are eligible to drive
user_age=int(input("enter your age"))
if user_age>=18:
    print("you can  drive")
else:
    print("you cannot drive")
#a program that asks user to enter a number
#and checks if number is even or odd evennum%==0

if num % 2 == 0:
    print(f"{num} is even")
else:
    print(f"{num} is odd")
#a program that asks user for two numvers
#and checks the greater of the two numbers

# Program that asks user for two numbers and finds the greater one

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

if num1 > num2:
    print(f"{num1} is greater than {num2}")
elif num2 > num1:
    print(f"{num2} is greater than {num1}")
else:
    print("Both numbers are equal")

#a program  that asks user for number and checks if its
#positive,negative or zero
num = int(input("Enter a number: "))

if num > 0:
    print("The number is positive")
elif num < 0:
    print("The number is negative")
else:
    print("The number is zero")

