#---------------1--------------
class Number:
 def even(self,num):
    if(num%2==0):
      print("Number is even")
    else:
      print("Number is odd")
n=Number()
n.even(4)

# ------------------2-------------


def largest(n1,n2):
     if(n1>n2):
        print(f"{n1} is greater Number")
     else:
       print(f"{n2} is greater Number")

largest(23,67)

# -------------------3------------------

def print_num(n):
  
    for i in range(n): 
      print(i)
print_num(10)

# -----------------------4---------------------
def print_sum(n):
    sum=0
    for i in range(n):
        sum +=i
    print(sum)
print_sum(10)

# ---------------------5----------------------
def print_table(n):
    for i in range(1,11):
        table = i*n
        print(table)
print_table(5)

# -------------------------6---------------------
def count_even():
    count=0
    list=[1,2,3,4,6]
    for i in range(len(list)):
        if list[i]%2==0:
             count+=1            
    print(count)
count_even()

# # --------------------------7----------------------
def find_max():
    largest=0
    list=[10,25,5,40,15]
    for i in range(len(list)):
        if list[i] > largest :
            largest=list[i]
    print(f"{largest} is largest number")
find_max()

# ------------------------11------------------------------
def fizzBuzz():
    for i in range(1,100):
        if i%3==0:
            print("Fizz")
        elif i%5 ==0:
            print("Buzz")
        elif i%3==0 and i%5==0:
            print("FizzBuzz")
        else:
            print("Invalide number")
fizzBuzz()

# ----------------------------12------------------------
def is_palindrome():
    name="madam"
    if(name==name[::-1]):
        print("string is palindrome")
    else:
        print("string is not palindrome")

is_palindrome()
# --------------------------13-------------------------

def vowels():
    name="arpita"
    count=0
    for i in range(len(name)):
      if name[i] in "aeiou":
        count +=1
    if(count>0):
     print("Total vowels is:",count)
    else:
      print("No vowels found")
vowels()

# -----------------------14-------------------------
def second_largest():
    l=[34,56,32,1,23,67]
    largest=0
    second=0
    for i in range(len(l)):
        if l[i]>largest:
            second=largest
            largest= l[i]
        elif  l[i]>second and  l[i]!=largest:
            second= l[i]
    print("Second largest number is:",second)
second_largest()

# ---------------------------15--------------------------
import random

def guessing_game():
    num=random.randint(1,10)

    while True:
        guess = int(input("Guess a no. between 1 and 10:"))

        if guess == num:
            print("correct guess! You won.")
            break
        elif guess>num:
            print("Too high! Try again")
        else:
            print("Too low! Try again")

guessing_game()

# -------------------------Grade--------------------------
def marks(marks):

 if marks >= 90 and marks<=100:
    print("A")
 elif marks >=80 and marks<=89:
   print("B")
 elif marks >=70 and marks<=79:
    print("C")
 elif marks>=60 and marks<=69:
    print("D")
 else:
   print("F")
marks(67)

 
