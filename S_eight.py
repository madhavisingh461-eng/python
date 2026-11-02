# 02/10/26


# Q1. Difference between Sum of Odd numbers and Sum of Even Numbers

# Take an integer N as input. Calculate the sum of even numbers and the sum of odd numbers from 1 to N, then find the difference between the two sums.

# Example:
# Input: 5
# Output: 3


# n = int(input("Enter a number: "))

# even_sum = 0
# odd_sum = 0
# i = 1

# while i <= n:
#     if i % 2 == 0:
#         even_sum += i
#     else:
#         odd_sum += i

#     i += 1

# difference = abs(even_sum - odd_sum)

# print("Difference =", difference)



# Q2. Difference Between Largest and Smallest

# Take N numbers as input and calculate the difference between the largest and smallest number.

# Example:
# Input:
# 5
# 10
# 25
# 7
# 18
# 12

# Output:
# 22


# n = int(input("How many numbers? "))
# i = 1
# num = int(input("Enter number: "))

# largest = num
# smallest = num

# while i < n:
#     num = int(input("Enter number: "))

#     if num > largest:
#         largest = num

#     if num < smallest:
#         smallest = num

#     i += 1

# difference = largest - smallest
# print("Difference =", difference)


# Q3. Find the Smallest Number

# Take N numbers as input and determine the smallest number among them.

# Example:
# Input:
# 5
# 18
# 7
# 25
# 3
# 12

# Output:
# 3

# n = int(input("enter how many number:"))
# i = 1
# num = int(input("enter the number:"))
# smallest = num
# while i <= n:
#     num = int(input("enter the number:"))
#     if num < smallest:
#         smallest = num
#     i += 1
# print("Smallest=",smallest)


# Q4. Count Numbers Having Digit 0

# Take N integers as input and count how many of them contain the digit 0.

# Example:
# Input:
# 5
# 10
# 25
# 30
# 17
# 40

# Output:
# 3



# n = int(input("enter how many number:"))
# i = 1
# count = 0
# while i <= n:
#     num = int(input("enter the number:"))

#     if "0" in str(num):
#         count += 1
#     i += 1
# print("Count=",count)


# Q5. Count Numbers Ending with 5

# Take an integer N as input and count how many numbers from 1 to N end with the digit 5.

# Example:
# Input: 30
# Output: 3


# n = int(input("Enter a number: "))

# i = 1
# count = 0

# while i <= n:
#     if i % 10 == 5:
#         count += 1

#     i += 1

# print("Count =", count)


# Q6. Check Equal First and Last Digit

# Take an integer N as input and check whether its first digit and last digit are the same.

# Example:

# Input: 12341

# Output: Same


# n = int(input("enter the number:"))
# last = n %10
# temp = n
# while temp >= 10:
#     temp = temp//10
# if temp == last:
#     print("same")
# else:
#     print("Not same")

