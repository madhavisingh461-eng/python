#hybrid -> Combination  

class A:
    def show_a(self):
        print("This is A class")

class B(A):
    def show_b(self):
        print("This is a B class")

class C(A): #Hierarchial Inheritance
    def show_c(self):
        print("This is C class")

class D(B,C): #Multiple Inheritance
    pass