# Student Management System

# Create a class called Student.

# Requirements:
# 1. Constructor accepts name, roll_number, and marks.
# 2. name should be public.
# 3. roll_number should be protected (_roll_number).
# 4. marks should be private (__marks).
# 5. Create a getter method get_marks().
# 6. Create a setter method set_marks(new_marks).
# 7. Marks must be between 0 and 100.
# 8. Create a method show_details() to display student information.

class Student:
    def __init__(self,name,roll_number,marks):
        self.name = name
        self._roll_number =roll_number
        self.__marks = marks
        
    def get_marks(self):
        return self.__marks
    
    def set_marks(self,new_mark):
        if 0 <= new_mark <=100:
            self.__marks = new_mark
            print("Marks updated successfully!")
        else:
            print("Invalid marks! Enter marks between 0 and 100.")
    
    def show_details(self):
        print(f"Student name :{self.name}")
        print(f"Roll Number :{self._roll_number}")
        print(f"Marks :{self.get_marks()}")
        

J = Student("Jagdish",101, 85)
J.show_details()
print("----------------------------------------")
J.set_marks(95)
print("Updated Marks:", J.get_marks())
print("----------------------------------------")
J.set_marks(150)


# Employee Salary Management System

# Create a class called Employee.
# Requirements
# 1. Create a constructor accepting:
#    - name
#    - employee_id
#    - salary
# 2. Use access modifiers:
#    - name → Public
#    - employee_id → Protected (_employee_id)
#    - salary → Private (__salary)
# 3. Create a getter method:
#    - get_salary() – returns the current salary.
# 4. Create a setter method:
#    - set_salary(new_salary) – updates salary only if it is greater than ₹0.
#    - Otherwise, display an error message.
# 5. Create a method show_details() to display employee information.

class Employee:
    def __init__(self,name,employee_id,salary):
        self.name = name
        self._employee_id = employee_id
        self.__salary = salary
        
    def get_salary(self):
        return self.__salary
    
    def set_salary(self,new_salary):
        if new_salary > 0:
            self.__salary = new_salary
            print("Salary updated successfully!")
        else:
           print("Invalid salary! Salary must be greater than 0.") 
           
    def show_details(self):
        print(f"Employee name : {self.name}")
        print(f"employee_id : {self._employee_id}")
        print(f"salary : {self.get_salary()}")

c = Employee("Jgdish","EMP101",40000)
c.show_details()
print("----------------------------------")
c.set_salary(50000)
print("Updated Salary:", c.get_salary())
print("-----------------------------------")
c.set_salary(-10000)


# Create a class called BankAccount.
# Requirements
# 1. Create a constructor accepting:
#    - account_holder
#    - balance
# 2. Use access modifiers:
#    - account_holder → Public
#    - balance → Private (__balance)
# 3. Create a getter method:
#    - get_balance() – returns the current balance.
# 4. Create a deposit(amount) method:
#    - Accept only positive amounts.
#    - Add the amount to the existing balance.
#    - Display a success message.
# 5. Create a withdraw(amount) method:
#    - Accept only positive amounts.
#    - Withdraw only if sufficient balance exists.
#    - Otherwise, display an appropriate error message.
# 6. Create show_details() to display account information.


class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder = account_holder
        self.__balance = balance
        
    def get_balance(self):
        return self.__balance
    
    def deposit(self,amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposit successful: {amount}")
        else:
            print("Invalid deposit amount!")
        
    def withdraw(self,amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif self.__balance >= amount:
            self.__balance -= amount
            print(f"Withdrawal successful: {amount}")
        else:
            print("Insufficient balance!")
            
    def show_details(self):
        print(f"Account Holder: {self.account_holder}")
        print(f"Current Balance: {self.get_balance()}")
            
b = BankAccount("Jagdish",10000)
b.deposit(5000)
b.withdraw(2000)
b.withdraw(20000)
print()
b.show_details()


































