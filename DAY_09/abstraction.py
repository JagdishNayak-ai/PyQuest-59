from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Dog barks")
d = Dog()
d.sound()



# Create an abstract class called Payment.
# Requirements:
# 1. Import ABC and abstractmethod.
# 2. Create an abstract method named pay(amount).
# 3. Create a child class CreditCardPayment.
# 4. Implement pay(amount) to display the payment amount.
# 5. Create an object of CreditCardPayment.
# 6. Make a payment of ₹5,000.

from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass

class CreditCardPayment(Payment):
    def pay(self,amount):
        print("Processing credit card payment...")
        print(f"Payment successful: ₹{amount}")

c= CreditCardPayment()
c.pay(5000)
    
    

# Shape Area Calculator
# Abstraction
# Create an abstract class called Shape.
# Requirements:
# 1. Create an abstract method calculate_area().
# 2. Create a child class Rectangle.
# 3. Its constructor should accept length and breadth.
# 4. Implement calculate_area() using:
   
#    \[
#    Area = length \times breadth
#    \]
# 5. Create a rectangle with length 10 and breadth 5.
# 6. Display its area.

from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass

class Rectangle(Shape):
    def __init__(self,length,breadth):
        self.length = length
        self.breadth= breadth
    def calculate_area(self):
         return self.length * self.breadth
        ## print(f"Area of rectangle:{area}")

x = Rectangle(10,5)
## x.calculate_area()
print(f"Area of rectangle: {x.calculate_area()}")
    

# Banking System using Abstraction
# Create an abstract class called Bank.
# Requirements:
# 1. Create an abstract method get_interest_rate().
# 2. Create a child class SBI.
# 3. Implement the method and return an interest rate of 6.5%.
# 4. Create another child class HDFC.
# 5. Implement the method and return an interest rate of 7%.
# 6. Create objects of both classes and display their interest rates.

from abc import ABC, abstractmethod

class Bank(ABC):
    @abstractmethod
    def get_interest_rate(self):
        pass
class SBI(Bank):
    def get_interest_rate(self):
        return "6.5%"
class HDFC(Bank):
    def get_interest_rate(self):
        return "7%"
    
s = SBI()
d = HDFC()
print(f"SBI Interest Rate: {s.get_interest_rate()}")
print(f"HDFC Interest Rate: {d.get_interest_rate()}") 
        


# Online Notification System
# Abstraction + Inheritance
# Create an abstract class called Notification.

# Requirements:
# 1. Create an abstract method send(message).
# 2. Create a child class EmailNotification.
# 3. Implement send() to display an email notification.
# 4. Create another child class SMSNotification.
# 5. Implement send() to display an SMS notification.
# 6. Create objects of both classes and send the message "Your order has been shipped!".


from abc import ABC, abstractmethod
class Notification(ABC):
    @abstractmethod
    def send(self,message):
        pass
class EmailNotification(Notification):
    def send(self,message):
        print ("Sending Email Notification:")
        print(message)
class SMSNotification(Notification):
    def send(self,message):
        print("Sending SMS Notification:")
        print(message)

e= EmailNotification()
s = SMSNotification()
e.send("Your order has been shipped!")
print()
s.send("Your order has been shipped!")


# Vehicle Rental System

# Create an abstract class called Vehicle.
# Requirements
# 1. Import ABC and abstractmethod.
# 2. Create an abstract class Vehicle.
# 3. Define two abstract methods:
#    - start_engine()
#    - calculate_rent(days)
# 4. Create a child class Car.
# 5. Implement both abstract methods:
#    - start_engine() should print "Car engine started!"
#    - calculate_rent(days) should calculate rent at ₹2,000 per day.
# 6. Create another child class Bike.
# 7. Implement both abstract methods:
#    - start_engine() should print "Bike engine started!"
#    - calculate_rent(days) should calculate rent at ₹500 per day.
# 8. Create objects of both classes.
# 9. Call both methods for each vehicle.


from abc import ABC,abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass
    @abstractmethod
    def calculate_rent(self,days):
        pass
    
class Car(Vehicle):
    def start_engine(self):
        print("Car engine started!")
    def calculate_rent(self,days):
        return days * 2000
    
class Bike(Vehicle):
    def start_engine(self):
        print("Bike engine started!")
    def calculate_rent(self,days):
        return days * 500

c= Car()
b = Bike()
c.start_engine()
print(f"Car rental for 3 days:₹{c.calculate_rent(3)}")

print()

b.start_engine()
print(f"Bike rental for 3 days:₹{b.calculate_rent(3)}")















































