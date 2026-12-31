#---------------1--------------------

a= int(input("enter your number"))

if(a<0):
    print("Number is Negative")
elif(a>0):
    print("Number is positive")
else:
 print("Number is Zero")

#-------------------2------------------
a=int(input("enter your No."))

if(a%2==0):
    print("Number is even")
else:
    print("Number is odd")

#---------------------3---------------

a=int(input("enter your No."))
b=int(input("enter your No."))

if(a>b):
    print("a is greater than b")
else:
    print("b is greater than a")

#--------------4----------------

a=int(input("enter your No."))
b=int(input("enter your No."))
c=int(input("enter your No."))

if(a>b & a>c):
    print("a is greater ")
elif(b>c & b>a):
    print("b is greater ")
else:
    print("c is greater ")

#--------------5------------

a=int(input("enter your age"))

if(a>=18):
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")

#----------------6-------------

year = int(input("Enter a year: "))

if year % 400 == 0:
    print("Leap Year")

elif year % 4 == 0 and year % 100 != 0:
    print("Leap Year")

else:
    print("Not a Leap Year")




#-------------7-------------
a=str(input("enter your alphabet"))

if(a in ('a','e','i','o','u')):
    print("alphabet is vowel")
else:
   print("Alphabet is consonant")

#------------------8----------------

a=int(input("enter your No."))

if(a % 5==0 & a % 11==0):
    print("Number is divisible by 5 & 11")
else:
    print("Number is not divisible by 5 & 11")

#-------------------9--------------------------

a=int(input("enter your No."))

if(a / 3!=0 and a / 7 !=0):
    print("Number is multiple by 3 & 7")
else:
    print("Number is not multiple by 3 & 7")

#---------------------10---------------------
a=int(input("enter your No."))
if(a>90 and a<100):
    print("Grade is A")
elif(a>80 and a<89):
    print("Grade is B")
elif(a>70 and a<79):
    print("Grade is C")
elif(a>60 and a<69):
    print("Grade is D")
else:
    print("Grade is F")

#----------------------11-------------------------
a=str(input("enter your alphabet"))

if(a==a.upper()):
 print("a is uppercase")
else:
 print("a is lowercase")

 #---------------------12----------------------
a=str(input("enter your alphabet"))

if(a in ('a','e','i','o','u')):
    print("alphabet is vowel")
else:
   print("Alphabet is consonant")

#------------------13--------------------------
s1=int(input("enter your side1 value."))
s2=int(input("enter your side2 value."))
s3=int(input("enter your side3 value."))

if(s1+s2>s3 and s2+s3>s1 and s1+s3>s2):
    print("Triangle is form")
else:
    print("Triangle is Not Form")

#----------------14--------------------
s1=int(input("enter your side1 value."))
s2=int(input("enter your side2 value."))
s3=int(input("enter your side3 value."))

if(s1 ==s2 ==s3):
    print("Triangle is Equilateral Triangle")
elif( s1==s2 or s2==s3 or s1==s3):
    print("Triangle is Isosceles Triangle")
else:
    print("Triangle is Scalene Triangle")

#------------------15------------------
a=int(input("enter your No."))
b=int(input("enter your No."))
c=int(input("enter your No."))
d=int(input("enter your No."))

if(a>b and a>c and a>d):
    print("a is largest ")
elif(b>a and b>c and b>d ):
    print("b is largest")
elif(c>a and c>b and c>d):
    print("c is largest")
else:
    print("d is largest")

#-------------------16------------------
a=int(input("enter your No."))

if(a>=100 and a<=999):
    print("Three digit Number")
else:
    print("Not a three digit Number")

#---------------------17------------------

units = int(input("Enter units: "))

if(units>=0 and units<=100):
    print(f"Electricity bill is:{units*5}")
elif(units>=101 and units<=200):
    print(f"Electricity bill is:{units*7}")
elif(units>=201 and units<=300):
    print(f"Electricity bill is:{units*10}")
else:
    print(f"Electricity bill is:{units*15}")

#-----------------------18---------------------

a = int(input("Enter your annual income: "))

if(a>= 0 and a<=400000):
    print("Income tax is 0")
elif(a>=400000 and a<=800000):
    print(f"Income tax is {(a*5)/100}")
elif(a>=800000 and a<=1200000):
    print(f"Income tax is {(a*10)/100}")
elif(a>=1200000 and a<=1600000):
    print(f"Income tax is {(a*15)/100}")
elif(a>=1600000 and a<=2000000):
    print(f"Income tax is {(a*20)/100}")
elif(a>=2000000 and a<=2400000):
    print(f"Income tax is {(a*25)/100}")
else:
    print(f"Income tax is {(a*30)/100}")

#-----------------------19---------------------
maths=int(input("Enter Maths marks: "))
English=int(input("Enter English marks: "))

if(maths>=35 and English>=35):
    print("Student is pass")
else:
    print("Students is Fail")
#-----------------------20---------------------
num = int(input("Enter a number: "))

if num >= 10 and num <= 50:
    print("Number is within the range")

else:
    print("Number is outside the range")
#-----------------------21---------------------
A =int(input("Enter your no"))
B =int(input("Enter your no"))

def add(A,B):
 print("Addition is :",A + B)

def sub(A,B):
 print("Substraction is :",A-B)

def div(A,B):
 print("Division is :",A/B)

def mul(A,B):
 print("Multipication is :",A*B)

add(A,B)
sub(A,B)
div(A,B)
mul(A,B)
#-----------------------22---------------------
year = int(input("Enter a year:"))

if year % 100 ==0 and year % 400 == 0:
    print("Century Leap Year")
elif year%100 ==0:
    print("Century year but not a Leap Year")
else:
    print("Not a Century Year")



#-----------------------23---------------------
month = int(input("Enter month no.(1-12)"))

if(month == 3 or month == 4 or month == 5 or month == 6):
  print("Summer")
elif(month == 7 or month == 8 or month == 9 or month == 10):
  print("Monsoon")
else:
  print("Winter")
#-----------------------24---------------------
month = int(input("Enter month no.(1-12)"))

if(month == 1 or month == 3 or month == 5 or month == 7 or month==8 or month==10 or month==12):
  print("31 days")
elif(month == 4 or month == 6 or month == 9 or month == 11):
  print("30 days")
else:
  print("28-29 days")
#-----------------------25---------------------
p=input("Enter your password")

if len(p)>=8 and any(ch.isdigit() for ch in p) and any(ch.isupper() for ch in p) and any(ch.islower() for ch in p):
    print("Valid Password")
else:
    print("Invalide Password")
#-----------------------26---------------------
a= int(input("Enter Age "))

if(a>=0 and a<=10):
  print("Free ticket")
elif(a>=11 and a<=65):
  print("Ticket Price is Rs.200")
else:
  print("Ticket Price is Rs.2")
#-----------------------27---------------------
a = int(input("Enter your purchase amount: "))

if(a>= 0 and a<=999):
    print("Discount is 0")
elif(a>=1000 and a<=1499):
    print(f"Discount {(a*5)/100}")
elif(a>=1500 and a<=2999):
    print(f"Discount is {(a*10)/100}")
else:
    print(f"Discount is {(a*15)/100}")

#-----------------------28---------------------
age = int(input("Enter your age"))
eyesight = input("Is your eyesight normal?:")

if(age>= 18 and eyesight == "yes"):
    print("Eligible for driving license")
else:
    print(" Not eligible for driving license")
#-----------------------29---------------------

username = input("Enter username: ")
password = input("Enter password: ")

if username == "arpita" and password == "534681":
    print("Login Successful")
else:
    print("Invalid username or password")

#-----------------------30---------------------


choice = int(input("Enter your choice: "))
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if choice == 1:
    print("Addition =", a + b)

elif choice == 2:
    print("Subtraction =", a - b)

elif choice == 3:
    print("Multiplication =", a * b)

elif choice == 4:
    if b != 0:
        print("Division =", a / b)
    else:
        print("Cannot divide by zero")

else:
    print("Thank you! Exiting program.")



