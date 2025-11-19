#File input output operation in Python 


#Readig a file
#f = open("sample.txt","r")

# line1 = f.readline()
# print(line1)
# line2 = f.readline()
# print(line2)
# line3 = f.readline()
# print(line3)
#data = f.read() #its read only first 6 character
#print(data)

#f.close()


#Writig a file

# f = open("sample.txt" , "w")

# f.write("i am learning a python and i want to build a Ai modles and chatbot is it help me to done this ")
# f.close()

#With syntax

# with open("sample.txt","w") as f:
#     f.write("hyyyy im sharda khapra a software enginner")

    
# with open("sample.txt","r") as f:
#     data = f.read()
# print(data)

#Delete file
#import os

# os.remove("demo.txt")


#Practice Questions 

# f = open("practice.txt","w")

#data = f.write("Hy Everyone .\n We are Learning File I/O \n Using java \n like programming in java")

#print(data)
#f.close()

# with open("practice.txt","r") as f:
#     data = f.read()
#     new_data = data.replace("java","Python")
#     print(new_data)

# word ="learning"
# with open("practice.txt","r") as f :
#     data = f.read()
#     if(data.find(word) != -1):
#         print("found")
#     else:
#         print("not found")


# def check_for_line():
#  word = "Learning"
#  line_no = 1
#  with open("practice.txt","r") as f:
#     for line in f:
#        if word in line:
#             print(line_no)
#             return line_no
#     line_no+=1
#  return -1       

# check_for_line()       # line number where th word exactly exist


#last Q -> count all even numbers 
count = 0
with open("number.txt","r") as f:
    data = f.read()
    print(data)
    
nums = data.split(",")

for val in nums:
    if(int(val)%2 == 0):
        count +=1
print(count)        