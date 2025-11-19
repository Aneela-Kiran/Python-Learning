#Loops in Python
#While loop

#Q1

#i = 1
#while i<=1000:
#  print(i)
#i+=1

#Q2

#i = 1000
#while i>=1:
#    print(i)
#    i-=1
#Q3
print("question 3 started")
#table = int(input("Enter which tabe you want to print"))
num = 1
#while num <= 10:
    #print(num)
  #  print(table*num)
    
  #  num+=1

#Q4

#nums= [1,4,9,16,25,36,49,64,81,100]
  
#idx=0

#while idx < len(nums):
  #  print(nums[idx])
  #  idx+=1

#Q5
numbers =(1,4,9,16,25,36,49,64,81,100)
#print(len(numbers))

i =0
#num=int(input("Enter a valuse to search :"))

# while i<len(numbers):
#         if(num == numbers[i]):
#           print("Yes X found at index" , i)
#           break
#         else:
#              print("finding...")
#         i+=1
           
print("End of loop")

#Continue Statement

# m = 0

# while m <= 10:
#      if(m%2==0):
#           m+=1
#           continue
#      print(m)
#      m+=1

#For Loop

# nums = [1,2,3,4,5,6,7,8,9]
# x=6
# idx = 0
# for element in nums:
#     if(element == x):
#       print("x found at idx :",idx)
#       break
#     print(element)
#     idx+=1

#Range function 

#print number from 1 to 100

#for i in range(1,100):
  # print(i)

#print numbers from 100 to 1

# for i in range(100 , 0 ,-1):
#   print(i)
 
# n=2

# for i in range(1,11):
#     print(n*i)

n = 5
fectorial = 1
for i in range(1 , n+1):
    fectorial*=i
   # fectorial+=1
print("Fectorial of n is ",fectorial)