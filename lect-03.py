#Lists and Tuples in Python 

#Lists is same like arrays 

#std =[1,2,3,4,5,6,7,8,9,10]
#print(std)
#print(type(std))

#Mutating is possible in lists 

#std[0]=0
#print(std)

#Slicing is also possible in lists
""""
print(std[3:7]) #first element included last not
print(std[ :7])
print(std[4:])

#Negative Slicing 
print("This is Negative Slicing .....")

print(std[-3:-1])#last 3 elements included last not
print(std[-5:])#last 5 elements
print("This is Negative Slicing .....")


#Lists Methods 

std.append(11)#add element at the end
print(std)

std.append(1)

std.sort()#sort the list
print(std)

std.sort(reverse=True)#sort the list in descending order
print(std)

fruits =["Banana", "Apples" ,"Pinaple" , "Grapes","Mnagoes" , "coconut" ,"food" , "linkwata"]#case-sensetives its first sort all alphabets 1st captital letter then small letter

fruits.sort()#sort the list
print(fruits)

#fruits.sort(reverse=True)#sort the list in descending order
#print(fruits)

fruits.insert(0,"Orange")#insert Orange at index 0
print(fruits)

fruits.remove("food")#remove food from the list
print(fruits)

fruits.pop()#remove last element from the list
print(fruits)

fruits.pop(6)
print(fruits)

"""



####################################

#Tuples

####################################

tup=(5,6,7,8,6,9)

print(tup)

print(type(tup))

tuple = (1,)

print(tuple)
print(type(tuple))#its a tuple

#Tuples are immutable

#Tuples Methods

print(tup.index(7)) #Find the index of given value
print(tup.count(6)) #Count the occurrences of given value

#Practice Questions 

#1. Write a program to count the number of occurrences of a specific character in a string.

name = "Aneela"

print(name.count("a"))

#2.
num1 =input("Enter 1st first movie name: ")

num2 =input("Enter 2nd movie name: ")
num3=input("Enter 3rd movie name: ")
           
movies=[]
movies.append(num1)
movies.append(num2)
movies.append(num3)

print(movies)


orignal_ist=["m","a","a","m"]

new_list=orignal_ist.copy()
print(new_list)

new_list.reverse()
print(new_list)

if(orignal_ist == new_list):
    print("The original list and the new list are the same.")
else:
    print("The original list and the new list are different.")
