"""
INHERITANCE
jab ek class dusri class ke sare attributes aur methode ko access kar paye
1.single level -> ek parent class aur ek child class .
2.multilevel
3.hierarchical
4.multiple
5.Hybrid
child class /Derived class -> jo properties (attributes/methode) ko inherit karti hai
parent class /Base class -> jisme properties (attributes/methods)hoti hai

# """
# class vehicle:
#     name = "vehicle"

#     def show(self):
#         print("This is vehicle class show method")

# class Electriccar(vehicle):
#     def hello(self):
#         print("This is Electriccar class....")

# obj = Electriccar()
# obj.show()
# obj.hello()

#single level inheritance

# class vehicle:#parant class / Base class
#     def _init_(self,name):
#         self.name = name

#     def show(self):
#         print(f"This is vehicle class show method,vehicle is{self.name}")

# class Electriccar(vehicle):#child class/Derived class
#     def hello(self):
#         print("This is Electriccar class....")

# obj = Electriccar( "Maruti")
# obj.show()

# class vehicle:#parant class / Base class
#     def _init_(self,name):
#         self.name = name

#     def show(self):
#         print(f"This is vehicle class show method,vehicle is{self.name},{self.battery}")

# class Electriccar(vehicle):#child class/Derived class
#     def _init_(self,name,battery):
#         super()._init_(name)
#         self.battery = battery

#     def hello(self):
#         print(f"This is Electriccar class....{self.name},{self.battery}")

# obj = Electriccar( "BMW",1200)
# obj.hello()


#mutilevel inheritance

class Vehicle:
    def __init__(self,name):
        self.name = name

    def show(self):
        print(f"This is Vehicle class{self.name}")

class ElectricCar(Vehicle):
    def __init__(self,name,battery):
        super().__init__(name)
        self.battery = battery

    def display(self):
        print("This is ElectricCar Class")

class PetrolCar(ElectricCar):
    def __init__(self,name,battery,mileage):
        super().__init__(name,battery)
        self.mileage = mileage

    def show2(self):
        print(self.name,self.battery,self.mileage)

    

obj = PetrolCar("BMW",1200,12)
obj.show2()


