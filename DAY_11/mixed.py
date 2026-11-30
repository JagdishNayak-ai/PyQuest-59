# Product.

# Requirements:
# 1. Create a constructor with:
#    - name
#    - product_id
#    - price
#    - quantity
# 2. Use access modifiers:
#    - name → Public
#    - _product_id → Protected
#    - __price → Private
#    - __quantity → Private
# 3. Create a get_price() getter method.
# 4. Create a set_price(new_price) setter method:
#    - Price must be greater than 0.
#    - Otherwise, display "Invalid price!"
# 5. Create a sell_product(amount) method:
#    - If amount is positive and sufficient quantity is available, reduce quantity.
#    - Otherwise, display "Insufficient stock!"
# 6. Create a show_details() method to display product information.


class Product:
    def __init__(self,name,product_id, price, quantity):
        self.name =name
        self._product_id = product_id
        self.__price = price
        self.__quantity = quantity
        
    def get_price(self):
        return self.__price
    
    def set_price(self,price):
        if price > 0:
            self.__price = price 
            print("Price updated successfully!")
        else:
            print("Invalid price!")
            
    def sell_amount(self,amount):
        if amount >=0 and self.__quantity >= amount:
            self.__quantity -= amount
            print(f"Sold {amount} units successfully!")
        else:
            print("Insufficient stock!")
            
    def show_details(self):
        print(f"Product Name:{self.name}")
        print(f"Product ID:{self._product_id}")
        print(f"Price:{self.get_price()}")
        print(f"quantity:{self.__quantity}")
        
            
            
p = Product("Laptop", "P101", 50000, 10)          
p.show_details()
print()

p.set_price(55000)
p.sell_amount(3)
p.sell_amount(15)
print()

p.show_details()



# ATM Management System
# Create a class called ATM.

# Requirements:
# 1. Create a constructor with:
#    - account_holder
#    - pin
#    - balance
# 2. Use access modifiers:
#    - account_holder → Public
#    - __pin → Private
#    - __balance → Private
# 3. Create a check_balance(entered_pin) method:
#    - Verify the PIN.
#    - If correct, display the current balance.
#    - Otherwise, display "Incorrect PIN!"
# 4. Create a change_pin(old_pin, new_pin) method:
#    - Verify the old PIN.
#    - New PIN must contain exactly 4 digits.
#    - Update the PIN if valid.
# 5. Create a withdraw(entered_pin, amount) method:
#    - Verify the PIN.
#    - Amount must be positive.
#    - Check sufficient balance.
#    - Deduct the amount if valid.
# 6. Create a deposit(amount) method:
#    - Accept only positive amounts.
#    - Update the balance.


class ATM:
    def __init__(self,account_holder,pin,balance):
        self.account_holder = account_holder
        self.__pin= pin
        self.__balance = balance
    
    def check_balance(self,entered_pin):
        if entered_pin == self.__pin:
            print(f"Current Balance:{self.__balance}")
        else:
            print("Incorrect PIN")
    
    def change_pin(self,old_pin,new_pin):
        if old_pin == self.__pin:
            if 1000 <= new_pin <= 9999:
                self.__pin = new_pin
                print("PIN changed successfully!")
            else:
                print("New PIN must contain exactly 4 digits!")
        else:
            print("Incorrect old PIN!")
            
    def withdraw(self,entered_pin, amount):
        if entered_pin != self.__pin:
            print("Incorrect PIN!")
        elif amount <= 0:
            print("Invalid amount!")
        elif self.__balance >= amount:
            self.__balance -= amount
            print(f"Withdrawal successful: {amount}")
        else:
            print("Insufficient balance!")
    
    def deposit(self,amount):
        if amount >=0:
            self.__balance += amount
            print(f"Deposit successful: {amount}")
        else:
            print("Invalid deposit amount!")
            

# Creating ATM object
atm = ATM("Jagdish", 1234, 20000)

atm.check_balance(1234)
print("--------------------------------")
atm.withdraw(1234, 5000)
print("--------------------------------")
atm.deposit(3000)
print("--------------------------------")
atm.withdraw(1234, 50000)
print("--------------------------------")
atm.change_pin(1234, 5678)
print("--------------------------------")
atm.check_balance(5678)    
                    

# Hospital Patient Management System
# Create a class called Patient.

# Requirements:
# 1. Create a constructor with:
#    - name
#    - patient_id
#    - age
#    - medical_bill
# 2. Use access modifiers:
#    - name → Public
#    - _patient_id → Protected
#    - __age → Private
#    - __medical_bill → Private
# 3. Create a getter method get_age().
# 4. Create a setter method set_age(new_age):
#    - Age must be between 1 and 120.
#    - Otherwise, display "Invalid age!"
# 5. Create a method add_medical_charge(amount):
#    - Amount must be positive.
#    - Add it to the existing medical bill.
# 6. Create a method make_payment(amount):
#    - Payment must be positive.
#    - Payment cannot exceed the medical bill.
#    - Deduct the payment from the bill.
# 7. Create show_details() to display patient information.


class Patient:
    def __init__(self,name,patient_id,age,medical_bill):
        self.name = name
        self._patient_id = patient_id
        self.__age = age
        self.__medical_bill = medical_bill
    
    def get_age(self):
        return self.__age
    
    def set_age(self,new_age):
        if 1< new_age <= 120 :
            self.__age = new_age
            print("Age updated successfully!")
        else:
            print("Invalid age!")
            
    def add_medical_charge(self,amount):
        if amount >=0:
            self.__medical_bill += amount
            print(f"Medical charge added: {amount}")
        else:
            print("Invalid medical charge!")
            
    def make_payment(self, amount):
        if amount <= 0:
            print("Invalid payment amount!")
        elif amount <= self.__medical_bill:
            self.__medical_bill -= amount
            print(f"Payment successful: {amount}")
        else:
            print("Payment exceeds pending bill!")

    # Display patient details
    def show_details(self):
        print(f"Patient Name: {self.name}")
        print(f"Patient ID: {self._patient_id}")
        print(f"Age: {self.get_age()}")
        print(f"Medical Bill: {self.__medical_bill}")
        
# Creating object
p = Patient("Jagdish", "P101", 22, 15000)
p.show_details()
print()
p.set_age(23)
p.add_medical_charge(5000)
p.make_payment(8000)
p.make_payment(20000)
print()
p.show_details()



































