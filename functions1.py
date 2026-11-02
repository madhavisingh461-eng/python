













# functions

# 1. build in function
# float()
# int()
# char()
# print()
# input()
# bool()
# len()

# 2.user defined functions

# defining a functions
# def hello():
#     print("how are you")

# calling a function
# hello()    


                   
#return 

# def hey():
#     return " how are you "  #return the value to the calling block

# a = hey()    #calling block captures the value
# print(a)
  
                          ########





#parameters and arguments

# def addition(a,b):  # you accept the parameters
#     print(a + b)

# addition(10,20)  # and you provide the arguments to the parameters

# addition(50,50)

#print in reverse order..
# def palindrome(a):
#     rev = 0
#     copy = a
#     while a != 0:
#         rev = rev* 10 + a%10
#         a = a//10
#     if copy == rev:
#         print(copy)

# for i in range(1,1000):
#     palindrome(i)   
 





#types of parameters

#default parameters
# def hello(a,b = 10):
#     print(a+b)

# hello(20,40)    

# def hello(a=20,b): #after default argument we not give positional arguments
#     print(a+b)
# hello(20,30)




# def information(name,age,number):
#     print("hello your info is")
#     print(name)
#     print(age)
#     print(number)
# information(number= 46020563, name = "harsh",age = 25)
# information()



#return == breakcase






#print numbers from 1 to 30
# you cannot use for and while loop
#you cannot uses print statement more than 1

# def numbers(n):
#     if n == 31:     #base case
#         return
#     print(n)
#     numbers(n+1)

# numbers(1)   
# 
# 
# # def numbers(n):
#      if n == 31:
#         return
#      numbers(n+1)
#      print(n)

# numbers(1)
    

#  



# def hello1():
#     hello2()
#     print("hello1")

# def hello2():
#     hello3()
#     print("hello2")

# def hello3():
#     hello4()
#     print("hello3")

# def hello4():
#     print("hello4")


# hello1()    

