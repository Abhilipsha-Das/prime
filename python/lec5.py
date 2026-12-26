# f = open("sample5.txt")     #file object        #default hai read mode
# '''
# agr same folder mai ho tow file ki bas naam likh do different mai hui tow uski poori directory liko
# '''
# data = f.read()
# print(type(data) )#string    (len(data) )   ((data) )
# f.close()

# ==========================================


# f = open("sample5.txt", "r")
# data = f.readline()
# print(data)

# data = f.readline()
# print(data)

# print("Data is:", repr(data))               #to check only
# f.close()


# ======================================================================================
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^write mode6^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ======================================================================================

# f = open("sample5.txt", "w")    #agr file exist krti h tow usko truncate(mitadegi fir likhegi) krdegi aur agr exist nhi krti tow new file create krdegi fir likhegi

# data = f.write("i'm a disco dancer")            #returns no.of characters and truncates the og file
# print(data)     #returns no.of characters written in file   #18

# bita = f.write("45")   #ussi wrritten file mai 45 write krdega
# print(bita) #returns no.of characters written in file through bita

# f.close()

# ..........................................................

# f = open("sample5.txt", "w")            #w aate hi clean ho jati h og file
           
# print(f)  #prints nothing.................to print use read first

# f.close()

# ..................................................................

# f = open("sample5.txt", "w")            #w aate hi clean ho jati h og file

# data = f.write("beeba")
# print(f)          #prints nothing

# f.close()
# ..................................................................

# f = open("sample5.txt", "w")            #w aate hi clean ho jati h og file

# data = f.write("beeba")
# f.write("56")           #this works as append no new line
# f.close()

# ..................................................................

# f = open("sample5.txt", "w")            #w aate hi clean ho jati h og file

# data = f.write("beeba")
# f.write("\n56")           #this adds a new line
# f.close()


# ======================================================================================
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^append  mode^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ======================================================================================


# f = open("sample5.txt", "a")          # existing file h tow jaha uski cursor end pe thi whi se write krega ....agr file exist nhi krti tow new file create krdegi fir likhegi      
# data = f.write("beeba")        

# f.close()

# ======================================================================================
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ x mode ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ======================================================================================



# f = open("sample5xmode.txt", "x")            #new file iss location pe iss name se create kr k usme write krdegi        
# data = f.write("beeba")        

# f.close()

# ======================================================================================
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ + mode ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ======================================================================================

# r+............................................


# f = open("sample5.txt", "r+")

# print(f.read())         #cursor read chalte end mai aagya 
# f.write("67")           #jidhr cursor end hui wha file mai 67 write hogi
# print(f.read())         # sab krne baad cursor jaha ruki whan se print hogi(bachi kuchi data)

# ----------------------
# f = open("sample5.txt", "r+")
# f.write("67")   # Ab cursor start mein hai, toh shuru ke 2 letters overwrite honge!
# f.close()

# # a+............................................f.seek(0)          # Cursor ko wapas start mein le aao


# f = open("sample5.txt", "a+")
#                             #read mtlb cursor k baad se read sadev
# print(f.read())         #cursor end mai h ,tow blank print hogi
# f.write("67")           #jidhr cursor end hui wha file mai 67 write hogi
# print(f.read())         # sab krne baad cursor jaha ruki wha se print hogi(blank)

# f.close()


# w+............................................


# f = open("sample5.txt", "w+")
                           
# print(f.read())         #sab clean ho jaayegi ,tow blank print hogi
# f.write("67")           #jidhr cursor end hui (mtlb starting)wha file mai 67 write hogi
# print(f.read())         # sab krne baad cursor jaha ruki wha se print hogi(blank)

# f.close()

#  ==================witth open=======================

# with open("sample5.txt","r") as f:
#     print(f.read())
    

    # .....................................
# with open("sample5.txt","r") as f:
#      print(len(f.read()))           #read ne file mai jo likha h usko return kiya fir len ne uski length  count kiya

#  ==================delete files=======================

# import os
# os.remove("sample5.txt")

#  ==================word search=======================
# ''' onlyread and no write so use read mode
# readline for line by line reading 
# check if word is present in line or not'''
# wrd = "pie"
# line = 0
# data = True             #data ki default value true li h
# with open("sample5.txt","r") as f:

#     while data:          #jab tak data ki koi value aati hogi
#         data = f.readline()
#         line+=1
#         if wrd in data:     #uss string ki word by word check karegi
#             print(f"word found at line number : {line}")
#             break
#         # else:
#         #     print(data)         #(optional)




#  ==================exception handling======================

# without exception handling__________________

# x = int(input("enter a number: "))
# ans = 10/x              #throws error if input is a string or 0 and the whole program crashes
# print(f"ans = {ans}")



# with exception handling__________________

# try:                        #predicted code that might cause error
#     x = int(input("enter a number: "))
#     ans = 10/x 

# except ZeroDivisionError:                                 #if this error occured then do this
#     print("divide by zero is not allowed")

# except ValueError:                                 #if this error occured then do this.   ye tow h inbuilt exception apne bhi exceptions defin kr skte h waise
#     print("invalid input")    

# else:                                                    #if no exception throws then this block is executed
#     print(f"answer is {ans}")

# finally:                                                #always gets excuted error or no error doesn't matter
#     print("program ended")    



# ======================================================================================
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^list comprehensions^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ======================================================================================

# without list comprehension ek list banao jo ki store krti h squares from 1-10

# lst = []
# for i in range(0,11):
#     lst.append(i*i)
# print(lst)    


# with list comprehension

# lst = [i*i for i in range(0,11)]
# print(lst)
# ........................................................
# lst1 = [i*i for i in range(0,11) if i%2!=0]               #if condition                  #list of odd numbers ka square
# print(lst1)

# ........................................................
# nums= [-9,0,-8,-6,8,9,4,-1]                 
# lst2 = [0 if val <0 else val     for val in nums]          #if else condition                  #usiing if else in output

# print(lst2)
# # .......................................................     

#withtout list comprrehension 


# fruits = []
# words = ["apple","mango","orange"]
# for word in words:
#     fruits.append(word.upper())
# print (fruits)    



# # with list comprehension

# words = ["apple","mango","orange"]

# words = [ word.upper() for word in words]  #creates new list

# print(words)


# ======================================================================
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^json^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^load-->json to python.......dump-->python to json

# # json format string to python object             #json string to python object or python dictionary

# import json

# json_string = '{"name":"ria","is_student":true,"salary":null}'            #json string in j son format ....in quotes and curly brace..........nulll........true
# py_obj = json.loads(json_string)  #python object or python dictionary
# print(py_obj)


# # ......................................................................

# # python object or python dictionary to json format string 

# import json
# py_obj = {"name":"ria","is_student":True,"salary":None}
# json_string = json.dumps(py_obj)
# print(json_string)

# ......................................................................

# # #read from json files

# import json
# with open("data.json","r") as f :
#     py_obj = json.load(f)                   #json waali file ko python object or python dictionary mai convert krke py_obj mai store krdiya
#     print(py_obj,type(py_obj))  #python object is a dictionary


# ......................................................................
# # #write to json files

# import json

# gyan = {
#     "fruit":"mango",                                #ye python objectformat or dictionary h
#     "season":"summer",
#     "veggies":"brocolli"
# }

# with open("data.json","w") as f:
#     json.dump(gyan,f)               #python format ko iss file object mai overwrite karo


    # _ _ _ _ __. _ _ _ _ _ _ __ _ _ _ _ _. __ _. ____ _ _.  _ _ __ _ __ _ _ _ _ _ _ _ __ 

# identatiion use kr k space add kr skte h taaki ek line mai pythoon format json file mai write na ho


# import json

# gyan = {
#     "fruit":"mango",                                #ye python format h
#     "season":"summer",
#     "veggies":"brocolli"
# }

# with open("data.json","w") as f:
#     json.dump(gyan,f,indent = 4,)  


# _ _ _ _ __. _ _ _ _ _ _ __ _ _ _ _ _. __ _. ____ _ _.  _ _ __ _ __ _ _ _ _ _ _ _ __ 
# we can sort the keys

# import json

# gyan = {
#     "fruit":"mango",                                #ye python format h
#     "season":"summer",
#     "veggies":"brocolli"
# }

# with open("/Users/abhilipshadas/Documents/code/filei/data.json","w") as f:
#     json.dump(gyan,f,indent = 4,sort_keys=True)  


# ====================assignment=======================
# 1................................
# with open("names.txt","w") as f :
#     for i in range(6):
#         name = input("enter name :")
#         f.write(name + "\n")        #next lin k liye ------   + "\n"
        
# with open("names.txt","r") as f :   
#     print(f.read())   




# 2..............................
# with open("log.txt","a") as f :
#     f.write("\nprogram ended successfully")


# with open("log.txt","r") as f :   
#     print(f.read())     


# # 3.....................................
# lst = [5,10,15,29,25]
# new_lst = [num for num in lst if num>15]
# print(new_lst)


# # 4......................................

# import json
# data = {
#     "rourkela":67890789,
#     "bbsr":65587676,
#     "sambalpur":98675768
# }
# with open("cities.json","w") as f:
#     json.dump(data,f,indent = 4)

# with open("cities.json","r") as f:
#     py_obj = json.load(f)
 
#     print(py_obj)



# city = input("enter new city : ")  
# population = int(input("enter new cities population : "))
# py_obj.update({city:population})


# with open("cities.json","w") as f:
#     json.dump(py_obj,f,indent = 4)



# # 5....................
# try:
#     with open("data.txt", "r") as f:
#         print(f.read())
# except FileNotFoundError:
#     print("File not found!")


