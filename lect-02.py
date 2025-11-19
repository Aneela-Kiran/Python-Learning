#Formate Specifier

print("Hello my name is Aneela \n I'm graduate ")



#strings 1st question

# name = input("Enter your name....")

# print("Hello", name)

# print(len(name))

str = "my college name is $ City college of sicence of $commerce its the best $ college  "

print(str.count("$"))

#String concatination 

firstName = "Aneela"
lastName = "Kiran"

fullName = firstName +lastName

print("my name is :",fullName)


#Length function in python
print("Length of full name is :",len(fullName))

print(len(firstName))

#Indexing of strings in python 

# clgName = input("Enter your college name ")
# print(len(clgName))
# print(clgName[5])
# print(clgName[4:7])
# print(clgName[-5])
# print(clgName[:-5])
# print(clgName[-5:])
# print(clgName[-5:-1])

#String functions 
"""
"upper()"
"lower()"
"strip()"
"replace()"
"find()"
"count()"
"split()"
"join()"
"""


print(firstName.find("A"))#return index of first occurance
print(lastName.count("a"))#return counts how many times this alphabet appears
print(lastName.capitalize())#return capitalized version of lastName
print(lastName.endswith("a"))#return True if lastName ends with "a"
print(firstName.replace("ee","i"))#return True if lastName ends with "a"
print(firstName.split("e"))

##########################################################

#If Elif statements 

##########################################################
a=4
b=5
if(a>b):
    print("a is greater than b")

marks = int(input("Enter your marks...."))


if(marks >= 90):
    print("your Grade is A+")
elif(marks >=80 and marks < 90):
    print("your garde is B+")  
elif(marks >=70 and marks < 80):
    print("youre grade is C")
else:
    print("Fail")         

#Nesting Statements 

age = int(input("Enter your age...."))

if(age>=18):
    if(age>=80):
        print("you are eligible for voting") 
    print("you are eligible for driving")
else:
    print("you are not eligible for voting or driving")


num = int(input("enter a number"))

if(num % 2 ==0):
    print("even number")
else:
    print("odd number")    


a = 4
b = 6
c = 7

if(a>b and a>c):
    print("a is the greatest")
elif(b>c):
    print("b is the greatest")
else:
    print("c is the greatest")