#car=colorengine,brand
class car:
    def __init__(self,brand,color,engine):
        self.brand=brand
        self.color=color
        self.engine=engine
    def __str__(self):
        return f"{self.brand}:{self.color}:{self.engine}"

    def display_info(self):
        return f"The car is {self.brand} in {self.color}"
    
#creating an object
car1=car(brand='BMW',color='white',engine=3000)
car2=car(brand='Urus',color='black',engine=10000)
#accessing the object attribute
print(car1.brand)
print(car1.color)
print(car2.brand)
#calling the display info()
print(car1.display_info())
print(car2.display_info())
print(car2)
