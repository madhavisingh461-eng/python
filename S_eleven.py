# 06/10/26


# Q1. Find the Largest of Three Numbers
# Create a function largest() that takes three numbers and returns the largest number.

# Example:
# Input: 12 45 23
# Output: 45


# def largest(a, b, c):
#     if a > b and a > c:
#         return a
#     elif b > a and b > c:
#         return b
#     else:
#         return c

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# result = largest(a, b, c)
# print(result)



# Q2. Check Prime Number
# Create a function is_prime() that takes a number and returns "Prime" if the number is prime, otherwise returns "Not Prime".

# Example:
# Input: 17
# Output: Prime


# def is_prime(n):
#     if n <= 1:
#         return "Not Prime"

#     i = 2
#     while i < n:
#         if n % i == 0:
#             return "Not Prime"
#         i += 1

#     return "Prime"

# n = int(input("Enter the number: "))
# result = is_prime(n)
# print(result)



 

# Q3. Sum of Digits
# Create a function sum_of_digits() that takes a number and returns the sum of its digits.

# Example:
# Input: 12345
# Output: 15

# def sum_of_digits(n):
#     i = 0
#     total = 0
#     while i<n:
#         last = n%10
#         total = total + last
#         n = n//10
#     return total
# n = int(input("enter the number:"))
# result = sum_of_digits(n)
# print(result)




# Q4. Reverse a Number
# Create a function reverse_number() that takes a number and returns its reverse.

# Example:
# Input: 1234
# Output: 4321

# def reverse_number(n):
#     rev = 0
#     temp = n
#     while n >0:
#         last = n%10
#         rev = rev*10 + last
#         n = n//10
#     return rev
# n = int(input("enter the number:"))
# result = reverse_number(n)
# print(result)



# Q5. Check Palindrome Number
# Create a function is_palindrome() that takes a number and checks whether it is a palindrome.
# Example:
# Input: 1221
# Output: Palindrome

# def is_palindrome(n):
#     rev = 0
#     temp = n
#     while n>0:
#         last = n%10
#         rev = rev*10 + last
#         n = n//10
#     if rev == temp:
#         return "palindrome"
#     else:
#         return "not palindrome"
# n = int(input("enter the number:"))    
# result = is_palindrome(n)
# print(result)





# Q6. Find GCD of Two Numbers
# Create a function gcd() that takes two numbers and returns their Greatest Common Divisor (GCD).

# Example:
# Input: 24 36
# Output: 12


# def gcd(a, b):
#     while b != 0:
#         rem = a % b
#         a = b
#         b = rem
#     return a
# a, b = map(int, input("Enter two numbers: ").split())

# result = gcd(a, b)
# print(result)



    
# Q7. Find the Largest Digit
# Create a function largest_digit() that takes a number and returns the largest digit present in it.

# Example:
# Input: 58321
# Output: 8

# def largest_digit(n):
#     largest = 0
#     while n >0:
#         last = n%10
#         if last > largest:
#             largest = last
#         n = n//10
#     return largest
# n = int(input("enter the number:"))
# result = largest_digit(n)
# print(result)




# Q8. Count Even and Odd Digits
# Create a function count_even_odd() that takes a number and returns the count of even and odd digits.

# Example:
# Input: 123456
# Output:
# Even digits: 3
# Odd digits: 3


# def count_even_odd(n):
#     even = 0
#     odd = 0
#     while n > 0:
#         last = n % 10

#         if last % 2 == 0:
#             even += 1
#         else:
#             odd += 1
#         n = n // 10
#     return even, odd
# n = int(input("Enter the number: "))
# result = count_even_odd(n)
# print("Even digits:", result[0])
# print("Odd digits:", result[1])





# Q9. Check Armstrong Number
# Create a function is_armstrong() that takes a number and checks whether it is an Armstrong number.

# Example:
# Input: 153
# Output: Armstrong



# def is_armstrong(n):
#     length = len(str(n))
#     total = 0
#     temp = n

#     while n > 0:
#         last = n % 10
#         total = total + last ** length
#         n = n // 10

#     if total == temp:
#         return "Armstrong"
#     else:
#         return "Not Armstrong"

# n = int(input("Enter the number: "))
# result = is_armstrong(n)
# print(result)




# Q10. Find the Second Largest Digit
# Create a function second_largest_digit() that takes a number and returns the second largest digit present in it.

# Example:
# Input: 58321
# Output: 5



# def second_largest_digit(n):
#     largest = -1
#     second = -1
#     while n > 0:
#         digit = n % 10

#         if digit > largest:
#             second = largest
#             largest = digit

#         elif digit > second and digit != largest:
#             second = digit
#         n = n // 10
#     return second
# n = int(input("Enter the number: "))
# result = second_largest_digit(n)
# print(result)


