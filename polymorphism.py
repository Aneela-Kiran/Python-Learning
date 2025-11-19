class Employee:
    def __init__(self,role,department,salary):
        self.role=role
        self.department=department
        self.salary=salary

    def ShowDetails(self):
        print("role :",self.role,"department:",self.department ,"salary:",self.salary)


class Engineer(Employee):
    def __init__(self,name,age):
        self.name=name
        self.age=age    
        super().__init__("Engineer","Development",70000)    

    def ShowDetails(self):
        super().ShowDetails()
        print("name:",self.name,"age:",self.age)

e1 =Engineer("Aneela","21")
e1.ShowDetails()

# Question 2 

class Order:
    def __init__(self,name,price):
        self.name = name
        self.price = price
    def __gt__(self,order2):#Dunder function for funding greater than value
        return self.price > order2.price

order1 =Order("Chips",50)
order2=Order("Burger",150)

if order1 > order2:
    print(order1.name,"is more expensive than",order2.name)
else:
    print(order2.name,"is more expensive than",order1.name)