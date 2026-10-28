# ----------------------------------classes and objects-----------------------------

# class Student:
#     college = "SRM"
#     subject = "Python"
#     year = "2nd"

# stu1 = Student()
# stu2 = Student()

# print(stu1)             #0x1007f46e0>
# print(stu1.college,stu1.subject,stu1.year)                  #SRM Python 2nd


# # ...........................................................

# class Student:
#     def __init__(self,name,cgpa):
#         self.name = name
#         self.cgpa = cgpa

# stu1 = Student("tia",10)
# stu2 = Student("pia",7)
# stu3 = Student("ria",10)

# print(stu1.name)
# print(stu2.name)
# print(stu3.cgpa) 

# ...........................................................

# class Student:
#     def __init__(self,name,cgpa):
#         self.name = name
#         self.cgpa = cgpa

#     def get_cgpa(self):
#      return self.cgpa
   

# stu1 = Student("tia",10)
# stu2 = Student("pia",7)
# stu3 = Student("ria",10)

# print(f"{stu1.name} has cgpa = {stu1.get_cgpa()}")

# -------------------------------constructor------------------------




# class Student:

#     def __init__(self):                         #default constructor
#      print("object is being constucted")


#     # def __init__(self,name,cgpa):           #parameterized constructor
#     #     self.name = name
#     #     self.cgpa = cgpa

    
# stu1 = Student("tia",10)
# stu2 = Student("pia",7)
# stu3 = Student("ria",10)

# print(f"{stu1.name}")


# ---------------------attributes----------------------
# class Student:
#     college_name = "ABC college"        #class
#     pi = 56

#     def __init__(self, name, gpa):

#         self.name = name          #instance
#         self_gpa = gpa
#         pi = 3.14

# stu1= Student ("Rahul", 9.2)
# # print (stu1.name)
# # print (Student.college_name)
# # print(stu1.college_name)
# print(stu1.pi)                #object waalli ki pi read hogi uski zyaada precedence hoti h
# print(Student.pi)     #class attrbute waali pi read hogi




# ----------------------methods-------------------------

#.................instance methods.....................class waali attribues and instance waali attributes sab accessible ho skti h

# class Laptop:
#     storage_type = "ssd"

#     def __init__(self, RAM, storage):
#         self.RAM = RAM
#         self.storage = storage

#     def get_info(self):
#         print(f"the laptop has {self.RAM} RAM & {self.storage} {stu1.storage_type}")
#                                          or
#         print(f"the laptop has {self.RAM} RAM & {self.storage} {Laptop.storage_type}")
# l1 = Laptop("8gb","512gb")    
# l2 = Laptop("128gb","256gb")

# l1.get_info()
# l2.get_info() 


# .............................class.............................



# class Laptop:
#     storage_type = "ssd"

#     def __init__(self, RAM, storage):
#         self.RAM = RAM
#         self.storage = storage

#     @classmethod
#     def get_storage_type(cls):
#         print(f"storage type is {cls.storage_type}")

# l1 = Laptop("8gb","512gb")    
# l2 = Laptop("128gb","256gb")

# Laptop.get_storage_type()             #class k naam se v hum  class attributes bula skte h
# l1.get_storage_type()


# ...........................static..............................


# class Laptop:
#     storage_type = "ssd"

#     def __init__(self, RAM, storage):
#         self.RAM = RAM
#         self.storage = storage

#     @staticmethod                 #have no access to class attributes and instance attributes,,,,,they r standalone methods
#     def calc_discount(price,discount):
#         final_price = price-(discount*price/100)
#         print(f"discounted price {final_price}")

# l1 = Laptop("8gb","512gb")    
# l2 = Laptop("128gb","256gb")

# l1.calc_discount(40_000,10)

# -------------------------question---product store----------------------


# class Product:

#     count=0                   #sabke liye same se count honi h tow class attribute liya

#     def __init__(self,name, price):
#         self.name = name
#         self.price = price
#         Product.count+=1          #class attribute ko access krne ka tarika

#     def get_info(self):   #instance method
#         print(f"price of {self.name} is {self.price}")

#     @classmethod
#     def get_count(cls):
#         print(f"the number of products are {Product.count}")    

#     @staticmethod
#     def get_discount(price,rate):
#         print(f"discounted price is{price- (price*rate)/100}")  


# p1 = Product("laptop",10_000)
# p1.get_info()
# p1.get_count()    
# # p1.get_discount(10_000,10)   


# ________________________oops pillar______________


# encapsulation...........public..................

# class bankaccnt:


#     def __init__(self,name, balance):
#         self.name = name
#         self.balance = balance              #public

# acc1 = bankaccnt("ria",10_00000)
# print(acc1.balance)


# encapsulation...........protected.................

# class bankaccnt:


#     def __init__(self,name, balance):
#         self.name = name
#         self._balance = balance              #protected

# acc1 = bankaccnt("ria",10_00000)
# print(acc1._balance)                #accesible

# encapsulation...........private.................

# class bankaccnt:


#     def __init__(self,name, balance):
#         self.name = name
#         self.__balance = balance              #private

#     def get_balance(self):
#         print(self.__balance)


#     def set_balance(self,newbalance):
#         self.__balance = newbalance  
    


# acc1 = bankaccnt("ria",10_00000)
# # # print(acc1.__balance)               #error not accessible
# # print(acc1._bankaccnt__balance)         #correct way

#                     #  or set and get methods

# acc1.get_balance()   
# acc1.set_balance(30_00000000000)            
# acc1.get_balance()   



# .........................inheritance...............................

# class employee:
#     start_tym = "10am"
#     end_tym = "5pm"

# class teacher(employee):
#     def __init__(self,subject):
#         self.subject = subject

# staff1 = teacher("maths")   
# print(staff1.subject, staff1.start_tym, staff1.end_tym)     


# .............single level inheritence........

# class employee:
#     start_tym = "10am"
#     end_tym = "5pm"

#     def change_tym_(self,newtymstart,newtymend):
#         self.start_tym = newtymstart
#         self.end_tym = newtymend

# class teacher(employee):
#     def __init__(self,subject):
#         self.subject = subject


# class adminstaff(employee):
#     def __init__(self,role):
#         self.role = role


# staff0 = adminstaff("manager") 
# staff1 = teacher("maths")   
# staff0.change_tym_("9am","4pm")
# print(staff1.subject, staff1.start_tym, staff1.end_tym)     
# print(staff0.role, staff0.start_tym, staff0.end_tym)



# .............multi level inheritence........

# class employee:
#     start_tym = "10am"
#     end_tym = "5pm"

# class adminstaff(employee):
#     def __init__(self,role):
#         self.role = role

# class accountant(adminstaff):
    
#     def __init__(self,role,salary):
#         super().__init__(role)             
#         self.salary = salary


# acc1 = accountant("CA",25_000)    

# print(acc1.role,acc1.salary,acc1.start_tym,acc1.end_tym)



# ..................multiple inheritance.................

# class teacher:
#     def __init__(self,salary):
#         self.salary = salary

# class student:
#     def __init__(self,gpa):
#         self.gpa= gpa

# class TA (teacher,student):               #maintain method of resolution order      
#     def __init__(self,gpa,salary,name):     #ye koi v order hoskti h
#         super().__init__(salary)            
#         teacher().__init__(self.gpa)     
#         self.name = name

# ta1 = TA(10,30_0000000,"ria")   

# print(ta1.name,ta1.gpa,ta1.salary)


# --------------abstraction-------------------------

# from abc import ABC, abstractmethod

# class animal(ABC):
#     @abstractmethod
#     def make_sound(self):
#         pass

# class Lion (animal):
    
#     def make_sound(self):
#         print("roar")

# class Cow(animal):
    
#     def make_sound(self):
#         print("moo")

# lion = Lion()
# lion.make_sound()

# cow = Cow()
# cow.make_sound()


# ________________________polymorphism___________________
# ................................funtion overloading
# class employee:
#     def get_designation(self):
#         print("designation = employee")


# class teacher(employee):
#     def get_designation(self):
#         print("designation = teacher")

# t1 = teacher()
# t1.get_designation()


# .......................duck typing................


# class teacher():
#     def get_designation(self):
#         print("designation = teacher")


# class accountant():
#     def get_designation(self):
#         print("designation = accountant")

# t1 = teacher()
# t1.get_designation()
# acc1 = accountant()
# acc1.get_designation()



# ======================assignment=========================



# # ......1

# class bankaccnt:


#     def __init__(self, accnt_num,owner_name, balance):
#         self.accnt_num = accnt_num
#         self.owner_name = owner_name
#         self.balance = balance

#     def deposit(self,deposit_amt):
#         if deposit_amt>=0:
#             self.balance+=deposit_amt
#             print(f"deposit amount:{deposit_amt}, new balance:{self.balance}") 
#         else:
#             print("deposit amount cannot be negative")  


#     def withdraw(self,withdraw_amt):
#         if self.balance-withdraw_amt>=0:
#             self.balance-=withdraw_amt
#             print(f"withdraw amount:{withdraw_amt}, new balance:{self.balance}") 
#         else:
#             print("balance cannot be negative") 

     
#     def check(self): 
#         print(f"current balance is : {self.balance}")

# acc1 = bankaccnt("axis34500079","ria",4500000000)

# acc1.deposit(45)
# acc1.withdraw(54500000000)
# acc1.check()


#  2........................

# class book:


#     def __init__(self, author,title):
#         self.author = author
#         self.title = title
#         self.list_of_reviews = []
#         self.count = 0                    #sab objects k alag alag count pf reviews hone ko h

#     def add_review(self,review):
#         self.list_of_reviews.append(review)
#         print("review added to the list successfully") 
#         self.count+=1


#     def count_review(self):
#         print(f"number of reviews are {self.count}")
    

#     def display_review(self):
#         print("the list of reviews :")
#         i = 0
#         for rev in self.list_of_reviews:
#             i+=1
#             print(f"{i}. {rev}")

# book1 = book("ria","my story")

# book1.add_review("epic")
# book1.add_review("the best story")

# book1.count_review()

# book1.display_review()



# ......3...........

# class student:
    
#     def __init__(self,nme,roll,marks):
#         self.__nme = nme
#         self.__roll = roll
#         self.__marks = marks

#     def get_info(self):
#         print(f"roll no. {self.__roll} named {self.__nme} scored {self.__marks}.")    

#     def set_name(self,nme):
#         if nme == "":
#             print("name can't be empty")
#         else:    
#             self.__nme = nme


#     def set_roll(self,roll):
#         if  roll>=1 and roll <=100  : 
#             self.__roll = roll
#         else:
#             print("roll no has to be between 1 to 100")    


#     def set_marks(self,marks):
#         if marks <0:
#             print("marks can't be negative")  
#         else:     
#             self.__marks = marks



# stu1 = student("ria",26,100)

# stu1.get_info()

# stu1.set_marks(23)

# stu1.get_info()
            



# ......4.........
# import math
# class shape:
#     def area(self):
#         pass

# class circle(shape):
#     def area(self,radius):
#         area = math.pi*radius*radius
#         return area


# class triangle(shape):
#     def area(self,base,height):
#         area = 0.5*base*height
#         return area

# class rectangle(shape):   
#     def area(self,length,breadth):     
#         area = length*breadth
#         return area


# s1 = circle() 
# s2 = triangle()
# s3 = rectangle() 

# print(f"area of circle= {s1.area(4)} ")
# print(f"area of triangle = {s2.area(3,4)} ")
# print(f"area of rectangle = {s3.area(4,5)} ")



# 5........................................


# class vehicle:

#     def __init__(self,brand,model):
#         self.brand = brand
#         self.model = model

# class bike(vehicle):
#    def __init__(self, brand, model, engine):
#         super().__init__(brand, model)
#         self.engine = engine

            

# # class car(vehicle):
# #     def __init__(self, brand, model, seats):
#         super().__init__(brand, model)
#         self.seats = seats    


# c1 = car("toyota","fortuner")
# b1 = bike("honda","pulsar")
# b1.set_eng("tnt")
# c1.set_seat("5")

# print (f"bike details:--\nbrand: {b1.brand}\nmodel: {b1.model}\nengine: {b1.engine}")

# print (f"car details:--\nbrand: {c1.brand}\nmodel: {c1.model}\nno. of seats: {c1.seats_in_car}")



# 6..................................

# from abc import ABC, abstractmethod

# class Employee(ABC):
#     @abstractmethod
#     def calculate_salary(self,salary,tax):
#         pass


# class Intern(Employee):
#     def calculate_salary(self,salary,tax):
#         print(f"final salary is {salary-((salary*tax)/100)}")

# class FullTimeEmployee(Employee):
#     def calculate_salary(self,salary,tax):
#         print(f"final salary is {salary-((salary*tax)/100)+10000}")

# class ContractEmployee(Employee):
#     def calculate_salary(self,salary,tax):
#         print(f"final salary is {salary-((salary*tax)/100)}")
        
# e1 = Intern()
# e2 = FullTimeEmployee()
# e3 = ContractEmployee()

# e1.calculate_salary(20000, 10)
# e2.calculate_salary(50000, 12)
# e3.calculate_salary(30000, 8)


# 7...................       

# class Person: 

#     def __init__(self,name,age=None,address=None):
#         self.name = name
#         self.age = age
#         self.address = address

#     def get_info(self):    
#        print(f"name: {self.name}")
#        if self.age is not None:
#            print(f"age: {self.age}")
#        if self.address is not None:
#            print(f"address: {self.address}")    

# p1 = Person("Ria")
# p2 = Person("Ria", 21)
# p3 = Person("Ria", 21, "Delhi")      

# p1.get_info()
# p2.get_info()
# p3.get_info()


# ......8.............

# class Player:

#     player_count = 0

#     def __init__(self,name,level):
#         self.name=name
#         self.level = level
#         Player.player_count+=1

#     def get_info(self):    
#         print(f"name: {self.name}, level: {self.level}")


# player1 = Player("ria",3)  
# player2 = Player("mia",2)   
# player3 = Player("tia",1)   

# player1.get_info()
# player2.get_info()
# player3.get_info()



# print(f"total no of players: {Player.player_count}")


# ............9.............

# class herbivore:
#     def eat_plants(self):
#         print("eats plants")

# class carnivore:
#     def eat_animals(self):
#         print("eats animals")

# class omnivore:
#     def eat_both(self):
#         print("eats both plants and animals")

# class bear(herbivore,carnivore,omnivore):
#     def bear_info(self):
#         print("bear is omnivorous")     

# b1 = bear()

# b1.bear_info()
# b1.eat_plants()
# b1.eat_animals()
# b1.eat_both()




# # 10...............

# class user:
#     def __init__(self,name):
#         self.name = name


# class message:
#     def __init__(self,sender,text):
#         self.text= text
#         self.sender = sender      


#     def show_message(self): 
#         print(f"{self.sender}: {self.text}")



# class chatroom:
#     def __init__(self,chat_room):
#         self.chat_room = chat_room
#         self.users_list =[]
#         self.messages_list = []


#     def join(self,user):
#         self.users_list.append(user)            
#         print(f"{user.name} entered the chat room.")


#     def leave(self,user):
#         self.users_list.remove(user)            
#         print(f"{user.name} left the chat room.")  



#     def send_message(self,user,text):
#         if user in self.users_list:
#             msg = message(user.name,text)
#             self.messages_list.append(msg)
#         else:
#             print("the user is not in chatroom ") 
            

#     def view_chat_history(self):
#         print("\nChat History:")
#         for msg in self.messages_list:
#             msg.show_message()        
            

# # Create users
# u1 = user("Ria")
# u2 = user("Aman")

# # Create chat room
# chat = chatroom("Python Chat")

# # Users join
# chat.join(u1)
# chat.join(u2)

# # Sending messages
# chat.send_message(u1, "Hi everyone!")
# chat.send_message(u2, "Hello Ria!")

# # View chat history
# chat.view_chat_history()

# # User leaves
# chat.leave(u2)




















