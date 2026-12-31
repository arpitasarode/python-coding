# class Student:

#     def __init__(self,student_name,student_age,student_roll_no):

#         self.__name = student_name
#         self.__age =student_age
#         self.__roll_no = student_roll_no

#     def get_student_info(self):

#         print(f"student name : {self.__name}")
#         print(f"student age :{self.__age}")
#         print(f"student Roll no :{self.__roll_no}")
#         print("------------------")

# s= Student("Arpita" ,21,49)
# s1=Student("Vaishnavi",21,69)

# s.get_student_info()
# s1.get_student_info()

# class Mybank :

#     def __init__(self,owner_name,acc_no,amount):
#         self.owner_name = owner_name
#         self.acc_no = acc_no
#         self.balance = amount

#     def get_balance(self):
#         print(f"Hello ,{self.owner_name} your available balance is {self.balance} in your account no {self.acc_no}")
#         print(" ")

#     def deposite_money(self,amount):
#         self.balance += amount
#         print(f"your credited amount {amount} in your acc no :{self.acc_no}")
#         self.get_balance()
#         print(" ")

#     def withdraw_money(self,amount):
#         self.balance -= amount
#         print(f"your debited amount {amount} in your acc no :{self.acc_no}")
#         self.get_balance()
#         print(" ")

# b=Mybank("trump","1234XX",34000)
# b2=Mybank("rahul","3214XX",7800)

# b2.get_balance()
# b2.balance -=100
# b2.deposite_money(4000)
# b2.withdraw_money(3400)

# class Students :

#     def __init__(self ,stud_name,marks,roll_no):
#         self.student_name = stud_name
#         self.marks=marks
#         self.roll_no = roll_no

#     def get_details (self):
#         print(f"Student Name is {self.student_name} . Your Roll No is {self.roll_no} And your marks is :{self.marks}")
#         print(" ")

#     def add_marks(self,marks):
#         self.marks += marks
#         print(f"hii , {self.student_name} your marks are increase by {marks} so your total marks :{self.marks}")
#         self.get_details()
#         print(" ")

#     def deduct_marks(self,marks):
#         self.marks -= marks
#         print(f"Hii,{self.student_name} your marks are decreases by {marks} so your total marks:{self.marks}")
#         self.get_details()
#         print(" ")

# s=Students("Avni",94,101)
# s1=Students("Sanika",89,102)

# s1.get_details()
# s1.add_marks(3)
# s.deduct_marks(4)
        

# class Shopping_card :

#     def __init__(self,customer_name,product_name, price,quantity):
#         self.Cname=customer_name
#         self.Pname=product_name
#         self.price=price
#         self.quantity=quantity

#     def get_details(self):
#         print(f"Hii,Customer Name is :{self.Cname} Your Product is {self.Pname} and its price is RS.{self.price} ,Quantity is {self.quantity}")
#         print(" ")

#     def add_quantity(self,quantity):
#         self.quantity += quantity
#         print(f"Hii,{self.Cname} Your product {self.Pname} Quantity {quantity} added So your total is {self.quantity} ")
#         self.get_details()
#         print(" ")

#     def remove_quantity(self,quantity):
#         self.quantity -= quantity
#         print(f"Hello ,{self.Cname} your product{self.Pname} Quantity {quantity} So your total is {self.quantity}")
#         self.get_details()
#         print(" ")

#     def calculate_total(self ,Total=0):
#         self.Total = self.price * self.quantity
#         print(f"Hello , Your total bill is {self.Total}")
#         self.get_details()
#         print(" ")

# s=Shopping_card("Avni","Top",699,3)
# s1=Shopping_card("Sanika","Jeans",1099,4)

# s1.get_details()
# s1.add_quantity(2)
# s1.calculate_total()
# s.remove_quantity(1)
# s.calculate_total()



class ATM:

    def __init__(self,owner_name,acc_no,pin,balance):
        self.owner_name = owner_name
        self.acc_no = acc_no
        self.pin=pin
        self.balance=balance

    def check_balance(self):
         print(f"Hii, {self.owner_name} Your Acc No. is {self.acc_no} And Available balance is{self.balance}")
         print(" ")

    def deposite(self,balance):
        self.balance += balance
        print(f"Hii,{self.owner_name} is your current balance is {balance} And {self.balance} is added")
        self.check_balance()
        

    def withdraw(self,balance):
        self.balance -= balance
        print(f"Hii,{self.owner_name} your amount is drecreas by {balance} And your current Available balance is {self.balance}")
        self.check_balance()
        

   
    def change_pin(self, old_pin, new_pin,):

      if old_pin == self.pin:
        self.pin = new_pin
        print("PIN updated successfully")

      else:
        print("Invalid PIN")



a=ATM("Arpita","1234XX",123456,56000)
a1=ATM("vikas","3456XX",456789,102000)

a.check_balance()
a.deposite(34000)
a.withdraw(2300)
a.change_pin(123456,987654)