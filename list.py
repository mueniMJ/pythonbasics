#list-a colloction of items stored in one variable
#list are ordered,changeable and allow duplicates
students=["Mueni","Ken","Jude","Juliet","Ivan"]
print(students)
mynum=[90,89,78,81,77]
print(mynum)
print(type(mynum))
#list constructor lis()
mycourses=list(("html","css","python"))
print(mycourses)
print(type(mycourses))
#access list item
print(students[1])
print(mycourses[2])
print(mycourses[-1])
#list methods len(),insert(),remove()
#len()
print(len(students))
print(len(mycourses))

students.append("Mueni")
print(students)
#remove()-remove an item
students.remove("Ken")
print(students)
#insert()-adds item at given index
students.insert (1,"Jude")
print(students)
#pop(),sort()
#loop
for a in students:
    print(a)
for x in mycourses:
    print(x)  
