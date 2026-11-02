# 03/10/26


# Q1. Reverse a Number

# Take an integer N as input and print its reverse.

# Example:
# Input: 12345
# Output: 54321

# n = int(input("enter the number:"))
# temp = n
# rev = 0
# while n > 0:
#     last = n%10
#     rev = rev*10 + last
#     n = n//10
# print(rev)




# Q2. Check Palindrome Number

# Take an integer N as input and check whether the number remains the same when its digits are reversed.

# Example:
# Input: 121
# Output: Palindrome

# n = int(input("enter the number:"))
# temp = n
# rev = 0
# while n>0:
#     last = n%10
#     rev = rev*10 +last
#     n = n//10
# if rev == temp:
#     print("palindrome")

# else:
#     print("Not palindrome")


# Q3. Count Digits Greater Than 5

# Take an integer N as input and count how many digits in the number are greater than 5.

# Example:
# Input: 583721
# Output: 3

# n = int(input("enter the number:"))
# count = 0

# while n > 0:
#     last = n % 10
#     if last > 5:
#         count += 1
#     n = n // 10

# print(count)    




# Q4. Product of Digits

# Take an integer N as input and calculate the product of all its digits.

# Example:
# Input: 234
# Output: 24

# n = int(input("enter the number:"))
# product = 1
# while n>0:
#     last = n%10
#     product = product*last
#     n = n//10
# print(product)



# Q5. Check Whether a Number Contains Digit 7

# Take an integer N as input and check whether the digit 7 is present in the number.

# Example:
# Input: 58371
# Output: Present

# n = int(input("Enter the number:"))
# found = false
# while n> 0:
#     last = n % 10
#     if last == 7:
#         found = true
#         break

#     n = n // 10  
# if found:
#     print("present")   

# else:
#     print("absent")   


# Q6. Count Digits Divisible by 3

# Take an integer N as input and count how many digits are divisible by 3, including 0.

# Example:
# Input: 93621
# Output: 3

# n = int(input("enter the number:"))
# count = 0
# while n>0:
#     last = n%10
#     if last%3 == 0:
#         count += 1
#     n = n//10
    
# print(count)



# Q7. Replace Every Digit with 9

# Take an integer N as input and create a new number by replacing every digit with 9.

# Example:
# Input: 1234
# Output: 9999


# n = int(input("Enter the number:"))
# a = 0
# place = 1

# while n > 0:

#     a = a + 9 * place
#     place = place * 10
#     n = n // 10

# print(a)



# Q8. Find the Second Largest Digit

# Take an integer N as input and find the second largest digit present in N.

# Example:
# Input: 5832
# Output: 5


# n = int(input("Enter the number: "))

# largest = -1
# second_largest = -1

# while n > 0:
#     digit = n % 10

#     if digit > largest:
#         second_largest = largest
#         largest = digit

#     elif digit > second_largest and digit != largest:
#         second_largest = digit

#     n = n // 10

# print("Second largest digit:", second_largest)




# Q9. Check Whether All Digits Are Even

# Take an integer N as input and check whether every digit of the number is even.

# Example:
# Input: 2486
# Output: Yes




# n = int(input("Enter the number: "))

# while n > 0:
#     digit = n % 10

#     if digit % 2 != 0:
#         print("No")
#         break

#     n = n // 10

# else:
#     print("Yes")





# Q10. Remove the Last Digit

# Take an integer N as input and remove its last digit using arithmetic operations.

# Example:
# Input: 12345
# Output: 1234

# n = int(input("Enter the number: "))

# n = n // 10

# print(n)
