#print( "hello world" )
#print("hello", "world")
#print("hello \nworld")
# print("hello \nworld","with python")

# --------------------------------------------------------

# name = "ria"
# age = 23
# pi = 3.14
# isPrime = None

# print(type(isPrime))
# print("my name is :", name)
# print("my name is", name,"I'm from Odisha.")
# print(name,age,pi)
# print(age-1)
# print("My age is:",age-1)

# ----------------------------------------------------------

# arithmetic operation of 2 nos
# a=10
# b=5
# print(a+b) #add
# print(a-b) #subtract
# print(a*b) #multiply
# print(a/b) #divide (takes float always)
# print(a%b) #modulo or remainder
# print(a**b) #power

#------------------------------------------------------------

# relational 
# a=10
# b=5
# print(a<b) 

#-----------------------------------------
# assignment 
# a = 10 
# a+=2
# a-=2
# a*=2
# a/=2
# a%=2
# a**=2
# print(a)

# --------------------------------------

# logical
# var = False
# print(not var)
# print((3>1)and(2>1))
# print((3>4)and(2>1))
# print((3>6)or(2>1))
# print()

# ---------------------------------------

# type conversion and casting
#casting(explicit)
# val = bool(-19)
# print(val, type(val))

# ans1= int(10+10.2)
# print(ans1, type(ans1))

# # conversion(implicit)
# ans2 = 10+10.2
# print(ans2, type(ans2))

# ---------------------------------------

# user input
# a = input("enter a number:")
# print(a)
# a = int(input("enter a number:"))
# b = int(input("enter a number:"))
# sum = a+b
# print(sum)
# ---------------------------------------

# average question
# a = float(input("enter a number:"))
# b = float(input("enter a number:"))
# avg = (a+b)/2
# print(avg)

# *********************************HOMEWORK*******************************

# 1 display message

# name = input("enter your name:")
# age = input("enter your age:")
# print(f"Hello {name}. You are {age} years old.")


# 2 input 2 integers and perforf arith metic operations

# a = int(input("enter an integer:"))
# b = int(input("enter an integer:"))
# print("the sum is:",a+b)
# print("the difference is:",a-b)
# print("the quotient is:",a/b)
# print("the multiplication is:",a*b)



#3 take 2 integers and one float and convert all of them to float and calculate their average

# a = float(input("enter an integer:"))
# b = float(input("enter an integer:"))
# c= float(input("enter a decimal no:"))
# print("average is:",(a+b+c)/3)




# 4 enter string container number convert it to int float and string and dislplay along with their types

# a = int(input("enter a number"))
# b= float(a)
# c= str(a)
# print(a,type(a))
# print(b,type(b))
# print(c,type(c))



# 5 expression

# x = 10 + 3 * 2 ** 2
# print(x)


# 6. swaptwo values

# a = int(input("enter a value of a:"))
# b = int(input("enter a value of b:"))
# print("before swapping:")
# print("a =",a)
# print("b =",b)
# print("after swapping:")

# # #using third variable
# c= a
# a= b
# b=c
# print("a =",a)
# print("b =",b)

# # without using a third variable
# a, b = b, a         #tuple unpacking shortcut in python likee this (a,b)=(b,a)
# print("a =",a)
# print("b =",b)



#7.     celcius dgree problem

# a = float(input("enter temperature in degree celcius:"))
# ft= a*(9/5)+32
# print("temperature in fahrenheit:",ft)



# 8.    area of circle

# r = int(input("enter radius of circle:"))
# area =3.14*r*r
# print("area of circle :",area)


# 9.    simple interest problem

# p = float(input("enter a principal value:"))
# r = float(input("enter rate:"))
# t = float(input("enter total amount:"))
# si = (p*r*t)/100
# print("simple interest:",si)




# 10.   take decimal input display real part and fractional part

# a = float(input("enter a decimal number:"))
# int_part= int(a)
# frac_part = a-int_part
# print("integer part is:",int_part)
# print("fractional part is:",round(frac_part,2))




