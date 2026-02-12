# dictionary – stores data in key:value pairs

student = {
    "name": "mueni",
    "age": 17,
    "city": "Tokyo"
}

print(student)
print(type(student))

# accessing values
print(student["name"])
print(student["city"])

# change value
student["city"] = "Nairobi"

# add key:value
student["course"] = "fullstack"
print(student)
# print all keys
print(student.keys())
# print all values
print(student.values())
# print all items (key:value pairs)
print(student.items())

# loop through keys
for key in student:
    print(key)

# loop through values
for value in student.values():
    print(value)

# loop through keys and values
for key, value in student.items():
    print(key, ":", value)
