
# #POLYMORPHISM -- Method Overridding

# class A:
#     def show(self):
#         print("This is Parent class A")


# class B(A):
#     def show(self):
#         print("This is child class B")

# obj = B()
# obj.show()




#Access modifiers:-

class Student:
    def __init__(self):
        self.name = "Madhavi" # Public Attribute
        self._age = 24  #Protected Attribute
        self.__marks = 70 #Private Attribut(kabhi bhi class ke bahr direct access nahi ho skta hai)

    def get_marks(self):      #Getter Method
        print(self.__marks)

    def set_marks(self,marks):   #Setter Method
        self.__marks = marks


    def __secret(self):   #Private Method
        print("This is Private Method")

    def show(self):
        self.__secret()


obj = Student()
obj.set_marks(55)
print(obj.name)
print(obj._age)
obj.get_marks()
obj.show()