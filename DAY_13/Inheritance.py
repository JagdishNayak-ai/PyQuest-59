# Single Inheritance – Student Management System

# Create two classes:

# Parent class: Person
# 1. Constructor with name and age.
# 2. Create show_person_details() to display name and age.
# Child class: Student(Person)
# 1. Constructor with name, age, and course.
# 2. Use super() to call the parent constructor.
# 3. Create show_student_details() to display all details.


class Person:
    def __init__(self,name , age):
        self.name = name
        self.age = age    
    def show_person_details(self):
        print (f"Name:{self.name}")
        print (f"Age:{self.age}")
        
class Student(Person):
    def __init__(self,name,age,course):
        super().__init__(name,age)
        self.course = course 
    def show_student_details(self):
        print(f"Name:{self.name}")
        print(f"Age:{self.age}")
        print(f"course:{self.course}")

s = Student("Jagdish", 22, "MCA AI & ML")
s.show_student_details()



# Animal Sound System
# Create two classes.

# 1. Parent class: Animal
# - Create a method make_sound().
# - Print "Animals make different sounds."
# 2. Child class: Dog(Animal)
# - Inherit from Animal.
# - Override the make_sound() method.
# - Print "Dog barks: Woof Woof!"
# 3. Another child class: Cat(Animal)
# - Inherit from Animal.
# - Override the make_sound() method.
# - Print "Cat meows: Meow Meow!"

class Animal:
    def make_sound(self):
        print(f"Animals make different sounds")
class Dog(Animal):
    def make_sound(self):
        print("Dog barks: Woof Woof!")
class Cat(Animal):
    def make_sound(self):
        print("Cat meows: Meow Meow!")       
        
a = Animal()
d = Dog()
c = Cat()
a.make_sound()
d.make_sound()
c.make_sound()


# Vehicle Management System
# Intermediate
#  Concept: Inheritance + super() + Method Overriding

# Scenario: Create a vehicle system where different vehicles have their own starting behaviour.
# 1. Parent class: Vehicle
# 1. Constructor with brand and model.
# 2. Create a method start() that prints "Vehicle is starting...".
# 3. Create a method show_details() to display brand and model.
# 2. Child class: Car(Vehicle)
# 1. Constructor with brand, model, and fuel_type.
# 2. Use super() to call the parent constructor.
# 3. Override the start() method to print "Car engine starts with a key!".
# 4. Create show_car_details().
# 3. Child class: Bike(Vehicle)
# 1. Constructor with brand, model, and engine_cc.
# 2. Use super() to call the parent constructor.
# 3. Override the start() method to print "Bike starts with a self-start button!".
# 4. Create show_bike_details().


class Vehicle:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model
        
    def start(self):
        print("Vehicle is starting...")
    
    def show_details(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        
class Car(Vehicle):
    def __init__(self,brand,model,fuel_type):
        super().__init__(brand, model)
        self.fuel_type = fuel_type
        
    def start(self):
        print("Car engine starts with a key!")
        
    def show_car_details(self):
        self.show_details()
        print(f"Fuel Type: {self.fuel_type}")
        
class Bike(Vehicle):
    def __init__(self, brand, model, engine_cc):
        super().__init__(brand, model)
        self.engine_cc = engine_cc

    def start(self):
        print("Bike starts with a self-start button!")

    def show_bike_details(self):
        self.show_details()
        print(f"Engine CC: {self.engine_cc}")
   
c = Car("Toyota", "Fortuner", "Diesel")
b = Bike("Yamaha", "R15", 155)
       
c.start()
c.show_car_details()
print()
b.start()
b.show_bike_details() 


































