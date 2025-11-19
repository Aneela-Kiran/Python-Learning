#Functios 
cities = ["Lahore","Multan","Islamabad","Kirachi","DGkhan","BWP","Rawalpindi",]

# def sum(list): #parameter
#      return len(list)

# print(sum([2,3,4,5,6,7,8,9]))

#Q2
# def print_list(list):
#      for item in list:
#           print(item ,end=" ")

# print_list(cities)

#Q3

def fectorial(n):
     fect=1
     for i in range(1,n+1):
          fect*=i
     print(fect)
fectorial(7) 

#Q4

def converter(usd_val):
     pkr_val = usd_val*270
     print(usd_val ,"USD = ",pkr_val , "Pkr")

converter(45)

#Q5
def cal_num(n):
     if n%2==0:
          print("Event number")
     else:
          print("Odd number")

cal_num(3)    

#Recursion Function 

