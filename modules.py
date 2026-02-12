#a module is a python file that can contain functions
#that we can reuse
print(help("modules"))
#import math
#import with an alias
import math as m
x=2
y=3
import random
import datetime


print(m.sqrt(25))
print(m.pi)
print(m.pow(x,y))
print(m.ceil(3.47))
print(random.randint(1,15))
#todays date and time
print(datetime.datetime.now())
today=datetime.datetime.now()
print(today.year)
print(today.month)
print(today.hour)