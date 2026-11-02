# 05/10/26

# Q1. Add Two Numbers
# Create a function add() that takes two numbers as arguments and returns their sum.

# Example:
# Input: 10 20
# Output: 30

# def addition(a,b):
#     print(a+b)
# addition(10,20)


# Q2. Check Even or Odd
# Create a function check_even_odd() that takes a number and returns whether it is Even or Odd.

# Example:
# Input: 7
# Output: Odd

# def check_even_odd(a):
#     if a%2 == 0:
#         print("even")
#     else:
#         print("odd")
# check_even_odd(7)



# Q3. Find Square
# Create a function square() that takes a number and returns its square.

# Example:
# Input: 6
# Output: 36


# def square(a):
#     print(a*a)
# square(6)


# Q4. Find Maximum
# Create a function maximum() that takes two numbers and returns the greater number.

# Example:
# Input: 15 25
# Output: 25


# def maximum(a,b):
#     if a>b:
#         return a
#     else:
#         return b
# n1 = int(input("enter the number1:"))
# n2 = int(input("enter the number2:"))
# result = maximum(n1,n2)
# print(result)


# Q5. Check Number
# Create a function check_number() that takes a number and checks whether it is Positive, Negative, or Zero.

# Example:
# Input: -8
# Output: Negative


# def check_number(a):
#     if a>0:
#         return "Positive"
#     elif a<0:
#         return "Negative"
#     else:
#         return "Zero"
# a = int(input("enter the number:"))
# result = check_number(a)
# print(result)



# Q6. Calculate Simple Interest
# Create a function simple_interest() that takes P, R, and T and returns the Simple Interest.

# Formula:
# SI = (P × R × T) / 100

# Example:
# Input:
# P = 1000
# R = 5
# T = 2

# Output:
# 100

# def simple_interest(P,R,T):
#     SI = (P*R*T)/100
#     return SI
# P = int(input("enter the price:"))
# R = int(input("enter the rate:"))
# T = int(input("enter the time:"))
# result = simple_interest(P,R,T)
# print(result)





# Q7. Find Cube
# Create a function cube() that takes a number and returns its cube.

# Example:
# Input: 4
# Output: 64


# def cube(a):
#     cube = a*a*a
#     return cube
# a = int(input("enter the number:"))
# result = cube(a)
# print(result)


# Q8. Check Voting Eligibility
# Create a function eligible() that takes age as an argument.
# If age is 18 or above, return "Eligible", otherwise return "Not Eligible".

# Example:
# Input: 20
# Output: Eligible


# def Eligible(a):
#     if a>=18:
#         return "Eligible"
#     else:
#         return "Not Eligible"
# a = int(input("enter the number:"))
# result = Eligible(a)
# print(result)


# Q9. Find Factorial
# Create a function factorial() that takes a number and returns its factorial.

# Example:
# Input: 5
# Output: 120


# def factorial(a):
#     fact = 1
#     i = 1
#     while i <= a:
#         fact = fact*i
#         i = i+1
#     return fact
# a = int(input("enter the number:"))
# result = factorial(a)
# print(result)


# Q10. Count Digits
# Create a function count_digits() that takes a number and returns the total number of digits.

# Example:
# Input: 12345
# Output: 5


# def count_digits(n):
   
#    i = 0
#    count = 0
#    while n>0:
#       last = n%10
#       count += 1
#       n = n//10
#    return count

# n = int(input("enter the numner:"))
# result = count_digits(n)
# print(result)