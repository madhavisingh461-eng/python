#DATA Abstraction

# from abc import ABC, abstractmethod
# class Parent(ABC): #Abstract class/Template class

#     @abstractmethod
#     def show(self):
#         pass

#     def display(self):
#         print("This is display function")

# class Child(Parent):
#     def show(self):
#         print("This is child class")

# obj = Child()
# obj.show()
# obj.display()


from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass

    def show(self):
        print("This is Parent class")

class UPI(Payment):
    def pay(self,amount):
        self.amount = amount #Instance Attribute
        print(f"Amount is {self.amount}")

class Card(Payment):
    def pay(self,amount):
        self.amount = amount #Instance Attribute
        print(f"Amount is {self.amount}")

    def details(self):
        print("This is Card Classmain")


obj = Card()
obj.pay(1000)
obj.details()