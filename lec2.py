# conditional statements

#                        VOTING  
# age = int(input("enter your age:"))
# if(age>=18):
#     print("you can vote and drive.")
# else:
#     print("you cannot vote and drive.")    


#                    TRAFFIC LIGHT
# col = input("enter colour:")
# if col=="red":
#     print("stop")
# elif col =="yellow":
#     print("look")
# elif col =="green":
#      print("go")    
# else:
#      print("wrong colour")    


#                 CHILD, TEEN ,ADULT
# age = int(input("enter your age:"))
# if(age<13):
#      print("child.")
# elif(age>=13)and(age<18):
#      print("teen.")
# else:
#      print("adult.")



#          LOG IN 
# unam = input("username:")
# pword = input("password:")
# if (pword=="1234")and(unam=="admin"):
#     print("log in succesful")
# else:
#     if unam !="admin":
#       print("wrong username")
#     elif pword !="1234":
#       print("wrong password")


# ================MATCH CASE====================

# col = input("enter colour:")
# match col:
#     case "red":
#         print("stop")
#     case "yellow":
#         print("look")
#     case "green":
#         print("go")        
#     case _:
#         print("wrong colour")    


# ------------print if it’s a multiple of 5 or not.-----------

# a = int(input("enter a number:"))
# if a%5==0:
#     print("it’s a multiple of 5")
# else:
#     print("not a multiple of 5")   
 

# ------------print if it’s even or odd-----------

# a = int(input("enter a number:"))
# if a%2==0:
#     print("even")
# else:
#     print("odd")  


# ------------while loop----------

# i = 1
# while i <= 5:
#     print(i)
#     i += 
                                # hum kuch v kahi se v iterator le skte h
                                # bas humko usko handle krne aata ho requirements k hisaab se


# i=5
# while i>0:
#     print(i)
#     i-=1

# --------------------break-------------------


# break for multiple of 6
# i = 1
# while i<=10:
#     if i%6 == 0:
#         break
#     print(i)  
#     i+=1  


# ---------continue------

# skip multiples of 3
# i = 0
# while i<10:
#     i+=1                   #update iterator before continue to avoid infinite loops
#     if i%3 == 0:
#         continue
#     print(i)  
    

# ----------for-----------------

# in--------loop over a squence
# print 0to5
# for i in range(6):                   #range se ek kam tak hoti h aur idhr in k baad ek sequence h
#     print(i)


# in----to check presence in as string


# looping over a string

# word = "abhilipsha"
# for ch in word:
#     print (ch)


# check if a character 'i' exists in a word

# word = "abhilipsha"
# if 'i' in word:
#     print ("'i' exists in word. ")


# ----------count number of 'i' in word
# c = 0
# word = "abhilipsha"
# for ch in word:
#     if ch == 'i':
#          c+=1
# print(f" 'i' occurs {c} times.")    


# -----------nested --------
# for i in range(1,4):             #1 to 3
#     for j in range(2,3):
#         print(f"({i},{j})")

#---------------range funtion--------- 

# single arguement -(default 0), stop
# for i in range(5):
#     print(i)


# double arguement -start, stop          stop se ek kam tak
# for i in range(1,5):
#     print(i)


# triple arguement -start, stop, step               start and step are optinal .....default step is 1
# for i in range(0,11,2):
#     print(i)




# ======================practice problem=================

# 1. multiplicatiion table of n using while

# n = int(input("enter a number"))
# i = 0
# while i<=10:
#     print(f"{n} x {i} = {n*i}")
#     i+=1



# odd numbers from 1 to 10, using continue and while

# i=0
# while i<10:
#     i+=1
#     if i%2==0:
#         continue
#     print(i)


# countvowels in a word using for loop

# i=0
# word = input("enter a word:")
# for ch in word:
#     if(ch=='a' or ch=='e' or ch=='i' or ch=='o' or ch=='u'):
#         i+=1
# print(f"number of vowels in {word} is {i}. ")   


# sum of n natural numbers using for loop
# sum=0
# n= int(input("enter a number"))
# for i in range(1,n+1):
#     sum+=i
# print(sum)    


#---------------------function---------------

# print hello

# def hello():
#     print("hello")
# hello()

# ................................
# fumction with parameters

# def sum(a,b):                               #parameters
#     print(f"sum of {a} and {b} is {a+b}")
# sum(5,6)                                     #arguements


# ................................
# function using return 

# def sum(a,b): 
#     return a+b                              
    
# print(f"sum of {5} and {6} is {sum(5,6)}")

# ..................................
# default parameters
# def sum(a,b=1):      # last one is default paramate....agr arguement 2and3 hogi parameter 2 and3 hogi but agar arguement 5 h tow parameter 5, 1 hogi 
#     return a+b                              
# print(sum(5))


# ------------------------lambda function---------------------------

# calculate square
# square = lambda x: x*x
# print(square(2))


# --------------------------practice_--------------------

# 1,   factorial of a number n using function

# def fact(a):
#     f=1
#     for i in range(1,a+1):
#         f*=i
#     return f    
# n = int(input("enter a number:"))
# print(f"factorial of {n} is {fact(n)}")


# ...............

# 2. lrgest of 3 numbers using function

#method 1
# def larg(x,y,z):
#     if x>=y and x>=z:
#         return x
#     if y>=x and y>=z:
#         return y
#     else:
#         return z

# a = int(input("enter a number"))    
# b = int(input("enter a number")) 
# c = int(input("enter a number")) 
# print(f"the largest of three is {larg(a,b,c)}")


# method 2 using pre-defined function 
# a = int(input("enter a number"))    
# b = int(input("enter a number")) 
# c = int(input("enter a number")) 
# print(f"the largest of three is {max(a,b,c)}")



# ==================assiggnment=================

# 1      tax rate
# sal = float(input("enter your salary:"))
# if sal<30000:
#     tax= (sal*5)/100
# if sal>=30000 and sal<=70000:
#     tax= (sal*15)/100
# if sal>70000:
#     tax= (sal*25)/100    

# tot_amt = sal - tax
# print(f"final amount after tax is {tot_amt}")    



# 2     even nos inclusive

# a = int(input("enter a number"))    
# b = int(input("enter a number")) 
# for i in range(a,b+1):
#     if i%2 == 0:
#         print(i)



# 3    digits of a number

# n = int(input("enter a number: ")) 
# while n>0:                      #in for loop step should be an integer
#     print(n%10)
#     n = n//10                 #use integer division to avoid malfunctiontiing due to float division


# 4.    count the number of digits

# n = int(input("enter a number: ")) 
# c = 0
# while n>0:                      
#     c+=1
#     n = n//10                
# print(f"number of digits {c}")


# 5.    function to print sum of number

# def sumnum(a):
    
#     sum = 0
#     while a>0:                      
#      sum+=a%10
#      a = a//10                
#     print(f"sum of digits {sum}")

# n = int(input("enter a number: ")) 
# sumnum(n)



# 6.   divisible by 3 and 5 between 0 to 100

# for i in range(0,101):
#     if i%3==0 and i%5==0:
#         print(i)



# 7.continuously take input and tell positive or negative until user enters quit

# while True:

#     n  = input("enter a number or enter quit to exit: ")

#     if n=="quit":
#         print("thank you")
#         break                                #elif needs a condition

   
#     try:                                    #otherwise try this block
#         num = int(n)

#         if num > 0:
#             print("positive")
#         elif num < 0:
#             print("negative")
#         else:
#             print("it's zero")

#     except ValueError:                         #if try block failed use except block
#         print("invalid input")




#8.       calculator

# def calc(a,b,operation):                             #parameter aur arguement ka naam same rahegi tabhi koi dikkat nhi
#     if operation=="+":
#         print(f"{a} {operation} {b} = {a+b}")
#     if operation=="-":
#         print(f"{a} {operation} {b} = {a-b}")
#     if operation=="*":
#         print(f"{a} {operation} {b} = {a*b}")
#     if operation=="/":            
#         print(f"{a} {operation} {b} = {a/b}")





# 


# a= int(input("enter a number : ")  )    
# b = int(input("enter a number : ")  ) 
# o=input("enter + for additiion \nenter - for subtraction \nenter * for multiplication \nenter / for division \n")
# calc(a,b,o)


# # 9.          prime            1 is not prime check for above 2

# def is_prime(n):
#     c=0
#     for i in range(2,n):           #prime number is divisible by only itself ,,,,,n se ek kam h mtlb c=0 honi chahiye
#         if(n%i==0):
#             c+=1
#     if c==0:
#         return True
#     else:
#         return False
    
# n = int(input("enter a number : "))  
# p =is_prime(n)
# if p==True:
#     print("its prime")
# if p==False:
#     print("not prime")    



# 10.     guessing game

# g = 77
# gss = int(input("guess the number : "))
# if gss>g:
#     print("too high")
# if gss<g:
#     print("too low")
# if gss==g:
#     print("correct")        






