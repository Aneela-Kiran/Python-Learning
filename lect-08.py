#OOP object oriented Programming 

class Student:
    name="Aneela"

std1 = Student()
print(std1.name)

#Constructor Function

class  Student:
    
    def __init__(self , name , marks):
        self.name=name
        self.marks=marks
    def cal_Average(self):
        sum = 0
        for val in self.marks:
             sum+=val
        print(sum) 
        print(self.name ,"your average score is:", sum/4) 
        

s1 = Student("aneela",[23,56,90,45])
s1.cal_Average()


#Question 2 

class Account:
    def __init__(self,balance,account):
        self.balance = balance
        self.account = account
    def credit(self,amount):
        self.balance +=amount
            
        print("After credit total balance is :" ,self.get_balance())
    def debit(self,amount):
        self.balance -=amount  
        
        print("After debit total balance is :", self.get_balance())
    def get_balance(self):
        return self.balance   
     
acc   = Account(10000,1234567)
print(acc.balance , acc.account)
acc.credit(2000) 
acc.debit(1000) 

#Del object 

del std1 
print(std1)