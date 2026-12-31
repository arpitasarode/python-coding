"--------------------Encapsulation-------------------------"

# class Mybank:

#   def __init__(self,owner_name,acc_no,balance):
#     self.__name=owner_name   # privacy(__)
#     self.__acc_no= acc_no     # protect(use the symbol "_")
#     self.__balance=balance

#   def get_balance(self):
#     print(f"hii,{self.__name} your available balance is {self.__balance}")

#   def deposite(self,balance):
#     self.__balance+= balance
#     print(f"your current available balance is {self.__balance} in your acc no is {self.__acc_no}")
#     self.get_balance()

#   def  withdraw(self,balance):
#     self.__balance-= balance
#     print(f"your amount is withdraw is {self.__balance}")
#     self.get_balance()

# b=Mybank("Arpita","1234XX",34000)
# b2=Mybank("sakshi","3214XX",7800)

# b.get_balance()
# b.deposite(9000)
# b.withdraw(3000)

# b2.get_balance
# b2.deposite(9800)
# b2.withdraw(2300)

"------------------------Inheritance-------------------"

# class Ironman:

#     def Tech (self):
#      print("i have my suit")
# class loki(Ironman):
#     def multiverse(self):
#        print("I handling multiverse")

# class thor(loki):
#    def godothunder(self):
#       print("i use thunder")

# class shaktiman(thor):
#    def gharghar(self):
#       print("gahr ghar ..")

# t=shaktiman()
# t.gharghar()

class UPI:
    def payment(self):
        print("payment is being successful..")

class Phonepay(UPI):
    def payment(self,amount):
        print(f"Rs.{amount} payment is done by Phonepay")

class Googlepay(UPI):
    def payment(self,amount):
        print(f"RS.{amount} payment is done by Googlepay ")

p=Phonepay()
p.payment(5000)
g=Googlepay()
g.payment(5600)






