#01/10/26

# Q1. Count Numbers Divisible by 3

# Take an integer N as input and count how many numbers from 1 to N are divisible by 3.

# Example:
# Input: 15
# Output: 5

# n = int(input("enter the number:"))
# i = 0
# while i <= n:
#     if i%3 == 0:
#         print(i)
#     i += 1




# Q2. Find the Largest Among N Numbers

# Take N numbers as input and determine the largest number among them.

# Example:
# Input:
# 5
# 10
# 25
# 7
# 18
# 12

# Output:
# 25

# n = int(input("Enter how many numbers: "))

# i = 1
# largest = int(input("Enter number 1: "))

# while i < n:
#     num = int(input("Enter a number: "))

#     if num > largest:
#         largest = num

#     i += 1

# print("Largest number is:", largest)




# Q3.
# Take N numbers as input. Calculate their average.

# Example:
# Input:
# 5
# 10
# 20
# 30
# 40
# 50

# Output:

# 30.0

# n = int(input("Enter how many numbers: "))

# i = 1
# total = 0

# while i <= n:
#     num = int(input("Enter a number: "))
#     total = total + num
#     i += 1

# average = total / n

# print("Average is:", average)





# Q4. Check Perfect Number

# Take an integer N as input and check whether it is a perfect number.

# A perfect number is a number whose proper factors add up to the number itself.

# Example:
# Input: 6
# Output: Perfect Number

# n = int(input("Enter a number: "))

# i = 1
# total = 0

# while i < n:
#     if n % i == 0:
#         total = total + i

#     i += 1

# if total == n:
#     print("Perfect Number")
# else:
#     print("Not a Perfect Number")

n = int(input("enter a number:"))




# Q5. Print Numbers Divisible by 10
# Take an integer N as input and print all the numbers from 1 to N that are divisible by 10.

# Example:
# Input: 50

# Output:
# 10
# 20
# 30
# 40
# 50

# n = int(input("enter the number:"))
# i = 0
# while i <= n:
#     if i%10 == 0:
#         print(i)
#     i += 1
    