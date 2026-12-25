
# #Imperative approach
# a = 12
# b = 13
# print(a+b)


# #Functional programming

# def addition(a,b):
#     print(a+b)

# addition(12,13)
# addition(40,50)

# #Object Oriented Programming



# class Factory:
#     a = 12 # Variable defined inside a class is called,attribute
#     def hello(): # Function defined inside a class is called,method
#         print("how are you")
# print(Factory.a)
# Factory.hello()




#Objects

# class Factory:
#     a = "hello I am an attribute"
#     def hello(s):
#         print("hello I am an method")

# obj = Factory() #obj becomes an object whi can anything this time
# obj2 = Factory()

# print(obj.a)
# obj2.hello()


#Consturctor:-
#function
# def factory(material.zips.pockets):
#     pass
# factory()

# class Factory:
#     def __init__(self,materials,zips,pockets):
#         self.materials = materials
#         self.zips = zips
#         self.pockets = pockets

#     def showdetails(self):
#         print(self.materials,self.zips,self.pockets)


# obj = Factory("Leather",3,3)
# obj2 = Factory("nylon",2,2)

# obj.showdetails()


#class22
#instance,methods


#class Animal:
#     gender = "Male" #class attribute - as it is not using any instance/object.created without using self.
#     def __init__(self,name,age):
        
#         self.name = name #instance attribute-they are created using an object,created using self.
#         self.age = age #insatnce attribute

#     def info(self): #insatnce method- created using self keyword
#         print("this is a method")

#     @classmethod #decorator
#     def clmethod(cls): #class method -> use of decorator,not rely on instnce specific data
#         print(f"{cls.gender} is your gender")

#     @staticmethod #doesnot need cls or self like any parameter as its first arguments
#     def hello(): #staticmethod
#         print("hello I am a static method")


# obj = Animal("lion",12)
# obj.info()

# obj.clmethod()

# obj.hello()



#make a student registration system ask for name ,age,number,blood group 

# class Registration:
#     def __init__(self,name,age,number,blood):
#         self.age = age
#         self.name = name
#         self.number = number
#         self.blood = blood

#     def info(self):
#         print(f"hello your name is{self.name}\nyour age is{self.age}\nyour number is{self.number}\nyour bloodgroup is{self.blood}")

# student1 = Registration("Madhavi",20,234567543,"B")    
# student2 = Registration("Madhu",20,2345537543,"A")    
# student3 = Registration("Minnie",20,234543543,"O")  

# student2.info()



#Inheritance
#1. Single level and multi level inheritance

# class Animal: #parent class,super class
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def info(self):
#         print(f"your name is {self.name} and your age is {self.age}")

# class Human(Animal): #child class,sub class
#     def __init__(self,name,age,number,bloodgroup):
#         super().__init__(name,age)
#         self.number = number
#         self.bloodgroup = bloodgroup


# class Robots(Human):
#     def __init__(self,name,age,number,bloodgroup,imei):
#         super().__init__(name,age,number,bloodgroup)
#         self.imei = imei

# obj = Animal("lion",12)
# obj2 = Human("Madhavi",20,7999504741,"B+")

# obj2.info()

#Mutiple inheritance
# class Animal:
#     name = "Lion"

# class Human:
#     name = "Madhavi"

# class Robots(Human,Animal):
#     pass

#Hierarchial Inheritance

# class Animal:
#     pass
# class Human(Animal):
#     pass
# class Robots(Animal):
#     pass



#Eancapsulation
#_name -- protected
#__name -- private


# class Animal:
#     __name = "lion"

#     def speak(self):

#         print("heloo I will roar")

# class Human(Animal):
#     def say(self):
#         print(f"hello my name is {super().name}")

# obj = Human()

# obj.say()


#Polymorphism

# class Animal:
#     name = "Lion"
#     def speak(self):
#         print("hello I roar")

# class Bird:
#     name = "sparrow"

#     def speak(self):
#         print("hello I tweet")

# obj = Animal()
# obj2 = Bird()

# obj.speak()
# obj2.speak()


# class Animal:
#     name = "lion"
#     def speak(self):
#         print("hello I roar")

# class Human(Animal):
#     name = "Madhavi"

#     def speak(self):
#         print("hello my name is Madhavi")

# obj = Human()
# obj.speak()


#Abstarction

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("hello I make woof sound!")
    def hello(self):
        print("I am a dog and I woof")

class cat(Animal):
    def sound(self):
        print("hello I make meow sound")
obj = Dog()