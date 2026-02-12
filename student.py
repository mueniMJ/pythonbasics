# Class - is a blueprint for creating objects
# Object - is an instance of a class
# Objects have attributes (data) and methods (functions)
# Student attributes: name, age, course

class student:
    # Constructor
    # Automatically called when creating an object
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course
    def __str__(self):
     return f"Name is {self.name}, Age: {self.age}, Course: {self.course}"
    def getemail(self):
       return f"{self.name}@emobilis.co.ke"
   #a method that displays student name and course
    def display_info(self):
       return f'The student is {self.name} and they are learning {self.course}'

#creating an object
#objectname=classname(values)
student1=student(name="mueni",age=17,course="cybersecurity")
#another object
student2=student(name="macey",age=19,course="fullstack")
print(student1)
print(student2)
#accessing the values
print(student1.name)
print(student2.age)
print(student2.name)
#calling the getemail()
print(student1.getemail())
print(student2.getemail())
#calling the display_info()
print(student1.display_info())
print(student2.display_info())