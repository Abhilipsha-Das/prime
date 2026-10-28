# ----------------------strings----------------------------------

# str1 = "abhilipsha"
# str2 = "das"

# print(str1)

# print(len(str1))          ##length 1 to n

# print(str1 + " "+ str2)           #concatenation

# for ch in str1:                 # string looping
#     print(ch)


#indexing
# print(str1[0])
# print(str1[5])
# print(str1[-1])
# s = str1[5]
# print(s)


#slicing
# print(str1[0:2])
# print(str1[2:])
# print(str1[:2])
# print(str1[::2])
# print(str1[::2])
# print(str1[-8:-1])
# print(str1[::-1])   #reversed string



# #.format()
# name = "ria" 
# age = 23
# print("my name is {}. i'm {} years old.".format(name ,age))
# print("the coordinates are {1},{0}".format("x","y"))
# print("my name is {n}. i'm {a} years old.".format(n="ria", a=23))

# #using f strings
# print(f"my name is {name }. i'm {age } years old.")

# text=f"my name is {name }. i'm {age } years old."
# print(text)
# print(f"the sum of 5 and 5 is {5+5}")



# ---------------------list---------------------------
# my_list = [0,1,2,4,5,4,6,6,7]
# my_list2 = ["apple", 5, 34.5, 'i']
# print(type(my_list))
# print(my_list2)

#...............accessing elements...............
# my_list = ["cherry","banana","mango","apple"]
# print(my_list[1])
# print(my_list[-1])

#...............modify elements,.................
# my_list = [0,1,2,4]
# my_list[0] = 10
# print(my_list)

# ..............slicing................
# my_list = [0,1,2,4,3,5,6,7,8]
# print(my_list[2:5])
# print(my_list[:5])
# print(my_list[:])
# print(my_list[::])
# print(my_list[::2])
# print(my_list[1::3])
# print(my_list[-5:-1:])
# print(my_list[::-1])              #reverse


# .............list methods.................

# my_list = [1,2,4,3,6,4,7,8]

# print(len(my_list))

# my_list.append(0)
# print(my_list)

# my_list.insert(3,10)
# print(my_list)

# my_list.sort()                     #ascending order
# print(my_list)

# my_list.reverse()
# print(my_list)

# my_list.sort(reverse=True)              #descending order
# print(my_list)


# ...............for lists..............

# my_list = [1,2,4,3,6,4,7,8]

# for num in my_list:    # can use any variable
#     print(num)

# ............linear search..........
# x = 6
# index=0
# my_list = [1,2,4,3,6,4,7,8]
# for num in my_list:   
#     if num==x:
#         print(f"present index number {index}")
#     index+=1    

# ------------tuples-----------

# tup = (10,20, 45,67, "dog")
# print(type(tup))
# print(tup)
# empty_tuple = ()
# print(empty_tuple)
# single_elemement_tuple = (4,)
# print(single_elemement_tuple)

# .........indexing (same as lists)........
# tup = (10,20, 45,67,9,8,"appple",7)
# print(tup[5])
# print(tup[-1])
# print(tup[5:8])
# print(tup[::-1])


#......... loops on tuples(same as lists)..............

# tup = (10,20, 45,67,9,8,6,80,7)

# for num in tup:
#     print(num)



# sum of all items
# s = 0
# for num in tup:
#     s+=num
# print(s)


# .............tuple methods.......

# tup = (1,2,2,2,3,4,4,5)

# print(tup.index(2))       #first occurence
# print(tup.count(2))         #no of occurence




# ------------------dictionaries------------

# d = {
#     "name" : "ria",
#     "age" : 23,
#     "state" : "odisha"
# }

# print(d, type(d))

# ..........accessing  values using key..............
# print(d["name"])
# print(d["age"])

# ...........dictionary methods.............

# print(d.keys())
# print(d.values())
# print(d.items())

# print(d.get("cgpa"))
# print("thank you")       #no crash
# print(d.["cgpa"])           #crashed as cgpa key doesn't exist
# print("thank you") 

# new_item = {"city":"rourkela"}
# d.update(new_item)
# print(d)

# d.update({"city":"rourkela"})
# print(d)

# ..............looping in dictionary.........

# d= {"name":"ria",
#     "subjects":["maths","english","science"],
#     "cgpa":9.7
#     }

# for key in d:
#     print(key)

# for value in d:
#     print(value)

# for key,value in d.items():
#     print(key,value)


# -----------------sets---------------

# s = {1,2,2,2,2,3,3,4}

# print(s, type(s))      # 1234
# print(len(s))           #4

# empty_set = set()
# print(type(empty_set))

# ........set methods..........

# s = {10,20,30,40}
# t = {40,50,60,70}

# s.add(50)
# print(s)

# s.remove(10)
# print(s)


# print(s.pop())

# s.clear()
# print(s)            #empty set is returned

# print(s.union(t))
# print(s.intersection(t))


# -----------------------student enrollment question (list of tuples)------------

# info = [
#         ("alice","math"),
#         ("bob","science"),
#         ("alice","science"),
#         ("charlie","math"),
#         ("bob","math"),
#         ("alice","english"),
#         ("charlie","english")
# ]

# for tup in info:
    # print(tup[0])       #name
    # print(tup[1])       #course

# .......list all unique courses....
# unique_courses = set()
# for name, course in info:
#     unique_courses.add(course)
# print(unique_courses)    


# .......list english students....
# engstu = set()
# for name, course in info:
#     if(course=="english"):
#         engstu.add(name)
# print(engstu)        

# .......create dictionary of (student:courses)

# dic = {}
# for name,course in info:
#     if(dic.get(name)==None):
#         dic.update({name:set()})
#         dic[name].add(course)
#     else:
#         dic[name].add(course)
# print(dic)        

        

# ===================assignment============

# 1.      palindrome string

# s = input("enter a string : ")
# rev = s[::-1]
# if s==rev:
#     print("it is palindrome")
# else:
#       print("it is not palindrome")   

# ................................................................

                    #    or


# s = input("enter a string : ")
# rev = ""
# for ch in s:
#     rev=ch+rev                     #   puts new character in front and reverses string 

# if s==rev:
#     print("it is palindrome")
# else:
#       print("it is not palindrome")  

# ............................................................

#                               or

# s = input("enter a string : ")
# rev = ""
# for i in range(len(s)-1,-1,-1):       #index waali for loop where i is integer
#     '''
#     start kam hona chahiye stop se aur ek baat
#     -1 indexing waali metthod use kr rhe h tow first element ki index length-1 hoti h 

#     '''
#     rev+=s[i]   

# if s==rev:
#     print("it is palindrome")
# else:
#       print("it is not palindrome") 

# ------------------------------------------------------------------------------------
#  2.   avg of all numbers in a list
# s = 0
# lst =[1,2,3,4,5,5]
# for num in lst:
#     s+=num
# print(f"average = {s/len(lst)}")    

# ------------------------------------------------------------------------------------
# 3.    input two list of integers, merge them, sort them
# lst1 =list(map(int,(input("enter a list of numbers(separated) by spaces").split())))
# print(f"first list is {lst1}")

# lst2 =list(map(int,(input("enter a list of numbers(separated) by spaces").split())))
# print(f"second list is {lst2}")

# merged_lst = lst1+lst2
# print(f"the merged list is {merged_lst}")

# merged_lst.sort()
# print(f"the final sorted list is {merged_lst}")


# ------------------------------------------------------------------------------------
# 4.    tuple of integers, create tuple of odd nos, create tuple of all even nos
# t = tuple(map(int,(input("enter a list of numbers(separated) by spaces").split())))
# print(f"entered tuple is {t}")

# eve_tup = ()
# odd_tup = ()
# for num in t:
#     if num%2==0:
#         eve_tup =eve_tup+(num,)                     #tuple can be added to a tuple
#     else:    
#         odd_tup =odd_tup+(num,)
# print(f"tuple of even numbers{eve_tup}")        
# print(f"tuple of odd numbers{odd_tup}")  

# ------------------------------------------------------------------------------------
# 5. create dictionary of student and marks .program is menu driven ask operations abcdand prforf on the list

# n = int(input("enter no. of students: "))

# student_dict = {}

# for i in range(n):                  #dictionary ki koi serial number nhi hoti
#     name = input("enter name: ")
#     marks = int(input("enter marks: "))
#     student_dict.update({name:marks})
# print(f"the dictionary is {student_dict}")    

# while True:
#     opt = input("enter:\na-to add a student\nb-to update mark\nc-search for student\nd-display all student marks\nquit-exit \n")

#     if opt=="a":
#         name=input("enter name: ")
#         student_dict.update({name:"not entered"})
#         print("name updated")

#     if opt=="b":
#         nme=input("enter name: ")
#         i=0
#         for name in student_dict:
#             if nme==name:
#                 mrk=int(input("enter marks: "))
#                 student_dict[nme]=mrk    
#                 print("marks updated")
#                 i+=1
#                 break
#         if i == 0:
#             print("name not found. enter name first")        

#     if opt=="c":
#         nme= input("enter name: ")
#         if nme in student_dict:
#                 print("present in list")
#         else:
#                 print("not present in list")       

#     if opt=="d":
#         print("student\t\tmarks")    #5tabs
#         print("-------------------------------")
#         for name,marks in student_dict.items():
#             print(f"{name}\t\t{marks}")        #7tabs one space

#     if opt=="quit":
#         print("thank you")
#         break        


# ------------------------------------------------------------------------------------
# 6.    list is given. create a dictionary and add the key and values as length of keys

# word = ["apple","cherry","mango","banana","kiwi"]
# dic = {}
# for wrd in word:
#     dic.update({wrd:len(wrd)})
# print(dic)    


# ------------------------------------------------------------------------------------
# 7.input a string and couunt no of spaces

# n = input("enter a string : ")
# c = 0
# for ch in n:
#     if ch==" ":
#         c+=1
# print(f"no. of spaces = {c}")        

# ------------------------------------------------------------------------------------
# 8.to check if two lists share coommon elements or not

# lst1 = list(map(int,(input("enter elelents of list separated by spaces").split())))
# lst2 = list(map(int,(input("enter elelents of list separated by spaces").split())))
# a = set()
# b = set()
# for i in lst1:
#     a.add(i)
# for j in lst2:
#     b.add(j) 
# if a.intersection(b)!=set():
#     print(f"common elements exists {a.intersection(b)}")
# else:
#     print("no common elements exists")     



# # ------------------------------------------------------------------------------------
# 9. given a list print all elements that appear more than once in a list      

# lst1 = list(map(int,(input("enter elelents of list separated by spaces").split())))

# seen = set()
# duplicates = set()
# for x in lst1:
#     if x in seen:
#         duplicates.add(x)
#     else:
#         seen.add(x)

# print("duplicates = ",duplicates)            


# # ------------------------------------------------------------------------------------
# 10.  print all unique characters and their count of unique characters


# s = input("Enter a string: ")

# unique_chars = set(s)     # set stores only unique characters

# print("Unique characters:", unique_chars)
# print("Count of unique characters:", len(unique_chars))
