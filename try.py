#try ..except
#"""
#try:
    #block of code that might cause an error
#except:
    #code that runs if error happen
#"""
try:
    num = int(input("Enter a number: "))
    print(20 / num)
except ZeroDivisionError:
    print("You cannot divide a number by zero")
#filenotfound
try:
    x=open('abcd.txt','r')
    print(x.read())
except FileNotFoundError:
    print("file not found")
