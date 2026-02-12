#elif-to test for multiplecondition
#"""
#if..else..else
#if condition
   #block of code to be executed if codition1 is true
#elif condition2:
    #block of code to be executed if neither of conditions are true
#"""
#a program that asks user marks then prints the grade
#80-100 -A
#70-80 -B
#60-70 -C
#50-60 -D
#else fail

marks = int(input("Enter your marks: "))

if marks >= 80 and marks <= 100:
    print("Grade = A")
elif marks >= 70 and marks < 80:
    print("Grade = B")
elif marks >= 60 and marks < 70:
    print("Grade = C")
elif marks >= 50 and marks < 60:
    print("Grade = D")
else:
    print("Fail")
#a program that asks user for ge then
#18-25=young adult
#25-40=adult
#40-60=mature adult
#60>-elderly
#<18-baby
# A program that asks user for age and prints the life stage

age = int(input("Enter your age: "))

# A program that asks user for age and prints the life stage

age = int(input("Enter your age: "))

if age < 18:
    print("Baby")
elif age >= 18 and age <= 25:
    print("Young Adult")
elif age > 25 and age <= 40:
    print("Adult")
elif age > 40 and age <= 60:
    print("Mature Adult")
else:  # age > 60
    print("Elderly")


