# #1. Imperative Approach
# a = 10
# b = 20
# print(a+b)

# #2. Functional Approach
# def add(a,b):
#     return a,b


#3. Object Orientes Approach.(classes, objects)

"""
class -> Just a blueprint(Attributes/methods)
object -> Instance of the class

Encapsulations
Inheritance
Polymorphism
Data Abtraction

"""

# class Animal:
#     a = "Lion"# Attributes #class attribute

#     def hello(self): #methods
#         print("This is Hello Function")

# obj = Animal()
# obj1 = Animal()

# obj1.hello()
# print(obj.a)

#constructor -> jaise hi class ka object banega constructor run hoga, and it will ask for some inputs if not guven the code will not work
#if more than one constructor it overwrites with new..

# class Vehicle:
#     def __init__(self):#declaration
#         print("This is constructor")

#     def show(self):
#         print("This is show method")
      #@staticmethod #Neeche wale function ko object ki koi need nahi hai toh run hone ke liye
      #def show(self):
      #    print("This is show method")

# obj = Vehicle() #initialisation
# obj.show()


# class Vehicle:
#     def __init__(self,color,price,fuel_type):
#         self.color = color# instance attribute(object,self)
#         self.price = price
#         self.fuel_type = fuel_type
#         print(self.color,self.price,self.fuel_type)
# obj = Vehicle("Red", "10lk","CNG ")


# class Students:
#     age = 21

#     @classmethod #jo sirf class k ander kam krega
#     def show(cls):
#         print(cls.age)
# obj = Students
# obj.show()


# class Students:
#     school = "DPS"

#     @classmethod 
#     def show(cls):
#         cls.school = "KV"
#         print(cls.school)
# s1 = Students()

    
class Calculator:
    def sum(self,a,b):
        self.a = a
        self.b = b
        print(f"sum : {a+b}")
c1 = Calculator()
c1.sum(10,20)

class Calculator:
    def multiply(self,a,b,c):
        self.a = a
        self.b = b
        self.c = c
        print(f"multiply : {a*b*c}")
c1 = Calculator()
c1.multiply(1,2,3)