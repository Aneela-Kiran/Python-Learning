#Inheritece 

class Car:
    colour="Blue"
    @staticmethod
    def start():
        print("Car is starting")

    @staticmethod
    def stop():
        print("Car is stopping")

    def __init__(self,name ,marks):
        self.name = name
        self.marks = marks
    
class Toyota(Car):
    def __init__(self,name):
        self.name = name

    def welcome(self):
        print("Hello welcome to toyota")

c1 = Toyota("toyota")

print(c1.colour)
c1.welcome()

c1.start()


#Multi-Level inheritence 

class Grandparent:
    name="Grandparent"
    
    def greet(self):
        print("Hello from grandparent")
class Parent(Grandparent):
   
    def greet(self):
        print("Hello from parent")

class Child(Parent) :
    @staticmethod
    def eyeColor():
        print("Eye color is brown")


person = Child()
person.greet()
print(person.name)

#Multiple inheritence

class A:
    def __init__(self,type):
        self.type = type
    def feature1(self):
        print("Feature 1 working")

class B:
    def feature2(self):
        print("Feature 2 working")

class C(A,B):
    def feature3(self,type):
        super().__init__(type)
        print("Feature 3 working")

obj = C("SUV")
obj.feature1()
obj.feature2()
obj.feature3("yuu")

#Super , class , property Methods

#Super method is used to call the parent class method
#Class method is used to access the class variables 
#Property method is used to access the methd as a peroperty
#Private variables are variables that are not accessible outside the class
#Private variables are defined by using __ before the variable name
#Protected variables are variables that are accessible only within the class and its subclasses
#Protected variables are defined by using _ before the variable name

