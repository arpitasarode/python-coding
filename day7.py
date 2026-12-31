# class Person():                                         #class

#     def greeting(self):                                  #function
#         print("hello guys lets go to the shopping ")     # method

# p= Person()                                              #invoke

# p.greeting()


   # class Home:

#     def fridge(self):
#         print("coldrink")

#     def sofa(self):
#         print("relaxing")

#     def AC(self):
#        print("temperature")

#     def TV(self):
#         print("watching the movie")

# h= Home()

# h.fridge()
# h.AC()
# h.TV()
# h.sofa()


# 

# class Person:

#     def __init__(self,person_name,person_age,person_designation):        #constructor
#         self.name=person_name 
#         self.age=person_age
#         self.designation=person_designation

#     def info(self):
#         print(f"My name is {self.name}")
#         print(f"My age is {self.age}")
#         print (f"My designation is {self.designation}")
#         print()
        

# p = Person("Arpita" ,21,"engg")
# p1 = Person("Sayali", 22, "manager")
# p.info()
# p1.info()

# class Student:

#     def __init__(self,student_name,student_age,student_course,student_city,student_marks):
#         self.name=student_name
#         self.age=student_age
#         self.course=student_course
#         self.city=student_city
#         self.marks=student_marks

#     def info(self):
#         print(f"Student name is {self.name}")
#         print(f"Student age is {self.age}")
#         print (f"Student course is {self.course}")
#         print(f"Student city is {self.city}")
#         print(f"Student Marks is {self.marks}")
#         print()

# s=Student("Arpita",21,"Data Science","Nashik",98)
# s1=Student("Sakshi",22,"Machine Learning","Nashik",98)
# s.info()
# s1.info()      

# class Family:

#   def __init__(self,family_name,family_members,family_city,family_country):
#       self.name=family_name
#       self.members=family_members
#       self.city=family_city
#       self.country=family_country

#   def info(self):
#     print(f"My family name is {self.name}")
#     print(f"My family memebers are {self.members}")
#     print(f"My family city is {self.city}")
#     print(f"My family country is {self.country}")
#     print()

# f=Family("Sarode",15,"nashik","India")
# f.info()

class Mobile:

    def __init__(self,mobile_name,mobile_price,mobile_model,mobile_color,mobile_camera,mobile_size):

      self.name=mobile_name
      self.price=mobile_price
      self.model=mobile_model
      self.color=mobile_color
      self.camera=mobile_camera
      self.size=mobile_size

    def info(self):
       print(f"My mobile name is {self.name}")
       print(f"My mobile price is {self.price}")
       print(f"My mobile model is {self.model}")
       print(f"My mobile color is {self.color}")
       print(f"My mobile camera is {self.camera}")
       print(f"My mobile size is {self.size}")

m=Mobile("Samsung",20000,"Samsung Galaxy S24","Blood red","13 mega px",10)
m.info()
