
# class Student:
#     def show(self):
#         print("welcome to python")
# s1 = Student()
# s1.show()

# class Car:
#     def show(self):
#         print("this is my car")
# s1 = Car()
# s1.show()

# class Student:
#     pass
# s1 = Student()
# s2 = Student()
# s1.name= "Ajay"
# s2.name="riya"
# print(s1.name)
# print(s2.name)

# class Animal:
#     name ="Dog"
# a1 = Animal()
# a2 = Animal()

# a1.name="Cat"
# print(a1.name)
# print(a2.name)



# class Mobile:
#     def show(self,name):
#         print(name)
# s1 = Mobile()
# s2 = Mobile()
# s1.show("iphone")
# s2.show("samsung")


#deafult constru tor
# class Student:
#     def __init___(self):
#         print("this is your conturctor class")
#     def show(self):
#         print("this is show method")
# s1 = Student()
# s1 = Student()
# s1.show()

#paramaterised
# class Student:
#     def show(self,materials,zips):
#         self.materials = materials
#         self.zips = zips
#         print(f"materils : {materials} and zips : {zips}")
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#         print(f"name:{self.name} and age:{self.age}")
# s1 = Student("ajitesh",100)
# s1.show("leather",4)

# class Factory:
#     def __init__(self,material,zips):
#         self.material = material
#         self.zips = zips
#     def show(self):
#         print(f"your show method will give you {self.materials} and {self.zips}")
# reebok = Factory("leather",10)
# reebok.show()

#inheritance

# class Factory:
#     a = "i am attribute in factory class"
#     def hello(self):
#         print("hello i am method in  factory class")

# class FactoryPune(Factory):
#     pass

# obj = FactoryPune()
# print(obj.hello())
