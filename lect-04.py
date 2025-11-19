#Dictionary in python basically its similar to objects in javascript in key-value pairs


student ={
"name":"Aneela",
"class":"BSIT",
"age":20
}

#print(student)
print(type(student))
print(student["age"])

student["name"]="Kiran"

print(student)

student["rollno"]=6
print(student)

#Methods of Dictionary

print(tuple(student.keys()))
print(tuple(student.values()))
print(list(student.items()))
pairs = list(student.items())
print(pairs[0])


#Nested Dictionary

College={
    "name":"Ali",
    "age":30,
    "department":{

        "name":"HR",
        "location":"Building A"   
    },
    "Teachers":["anum" ,"Ali" , "Sara","Anela"],
    "Cleaner":("hajra","shagufta" , "bibi Amna")
    
}

#item = list(College.items())
#print(item[2])


print(College["Teachers"][2])#Accessing Sara from the list of teachers

#department = list(College.get("department").items())

#print(type(department[0]))

#Update the age 

#College.update({"age":"42"})

#print(College)


#####################################

#Sets # sets are imutable and unique 

######################################


number ={1,2,3,4,5,6,3,2,1}
print(number)
print(type(number))
print(len(number)) 

#Methods of Sets

print(number)
number.add(7)
print(number)
number.remove(2)
print(number)
number.pop()
print(number)
# number.clear()
print(number)
print(len(number))

A ={2,1,3,4,6,8,1,9,7}
B ={0,10,2,1,15,17,11,18}
print("POPES VALUE")
print(A.pop())

union = A.union(B)
Intersection = A.intersection(B)

print(union)
print(Intersection)

setA=set()

print(len(setA))


###############################
#Practice Questions
###############################

#Q1

Synonym = {
    "Table": ["a pieace of furniture", "a list of fact and figure"],
    "cat" :"Asmall animal"
}
print(type(Synonym))
print(Synonym)

#Q2
classrooms = {"Python","C++","Java","Javascript","Python","C++","Python","Java","Javascript","C#"}
print(classrooms)
print(len(classrooms))
print(type(classrooms))

#Q3
marks={}

subject1 = int(input("Enter marks of subject 1: "))
marks["subject1"]=subject1
print(marks)

subject2 = int(input("Enter marks of subject 2: "))
marks["subject2"]=subject2
print(marks)

subject3 = int(input("Enter marks of subject 3: "))
marks["subject3"]=subject3
print(marks)

#Q3
values ={
    (int ,9),
    (float ,9.5),
}

print(values)