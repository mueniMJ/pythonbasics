#super/parent class
class Animal:
    def __init__(self,name):
        self.name=name
    def speak(self):
        return f"hello"
    def parentmethod(self):
        return f"hello from parent method"
#child or subclass
class dog(Animal):
    def childmethod(self):
        return f"hello from childmethod"
    def speak(self):
        return f"bark"
class cat(Animal):
    # Override speak method
    def speak(self):
        return "Meow"
# Create Employee class

class Employee:
    def __init__(self, name, monthly_salary):
        self.name = name
        self.monthly_salary = monthly_salary

    def annual_salary(self):
        return self.monthly_salary * 12


#create an object
mydog=dog("KELLY")
print(mydog.name)
#calling  a method from superclass
print(mydog.parentmethod())
#overides the parent speak method
print(mydog.speak())
#calling a method inside dogclass
print(mydog.childmethod())
#create a cat object
mycat=cat("Myesha")
#call the speak method
#create an employee class
#method-annual salary...*12
emp1 = Employee("John", 5000)
print("Employee Name:", emp1.name)
print("Annual Salary:", emp1.annual_salary())



    
    