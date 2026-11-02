# **Time:** 60 minutes   **Total Marks:** 50

# **Instructions:** Write a program for each question. Clearly show the input, output, and required logic. Each question carries 10 marks.

# 1. **Prime Numbers from 1 to N (10 marks)**
    
#     Take a positive integer N as input and print all prime numbers from 1 to N (inclusive). 
    
#     Note: 1 is not a prime number.
    
#     **Example:** Input: 10 → Output: 2, 3, 5, 7

# N = int(input("enter the number"))
# for num in range(2,N+1):
#     prime = True

#     for i in range(2,num):
#         if num % i == 0:
#             prime = False
#             break
#         if prime:
#             print(num,end="")



    
# 2. **Strong Number (10 marks)**
    
#     Given a non-negative integer, check whether it is a Strong number. The sum of the factorials of its digits must equal the original number.
    
#     **Example:** Input: 145 → Output: Strong Number (1! + 4! + 5! = 145)

n = int(input("enter the number"))
largest = 0
seclar = 0
while n >0:
    num = n%10
    if num > largest:
        seclar = largest
        largest = num
    else:
        num > seclar and num < largest
        seclar = num
    n = n // 10
print(f"largest i{largest} and seclar is {seclar}")            





    
# 3. **Armstrong Number (10 marks)**
    
#     Given a non-negative integer, check whether it is an Armstrong number. Raise each digit to the power equal to the number of digits, then check whether the sum equals the original number.
    
#     **Example:** Input: 153 → Output: Armstrong Number (1³ + 5³ + 3³ = 153)



# n = int(input("enter the number"))
# sum = 0
# temp = n
 

# while n > 0:
     
#      last = n % 10
    
#      sum = sum + last**length
#      n = n // 10
#  print(sum) 

#  if sum == temp:
#      print("Num is Armstrong Number")
#  else:
#      print("Num is not Armstrong Number")    


# n = int(input("enter the number"))
# sum = 0
# temp = n
# length = len(str(n))

# while n > 0:
#     last = n % 10
#     sum = sum + last**length
#     n = n//10
# print(sum)

# if sum == temp:
#     print("num is armstrong number")

# else:
#     print("num is not armstrong number")    
    



# 4. **Second Largest Digit (10 marks)**
    
#     Take an integer N as input and find the second largest distinct digits present in the number.
    
#     Example: Input: 58382






# #### 5. Check palindrome number (10 marks)

#         Take an integer N as input and check whether              the number remains the same when its digits               are reversed.

#       Example:
#       Input: 121

#       Output : Palindrome

n = int(input("enter the number"))
rev = 0


while n != 0:
    last = n%10
    rev = rev*10 + last
    n = n//10

print(rev)    
    
