# 09/10/26
# Q1. Find the Smallest Element

# Create a list of numbers and find the smallest element without using the min() function.

# Example:

# Input: [12, 5, 23, 8, 17]

# Output: 5

# arr = [12,5,23,8,17]
# smallest = arr[0]
# for elem in arr:
#     if elem < smallest:
#         smallest = elem
# print(f"smallest numbers:{smallest}")





# Q2. Count Positive and Negative Numbers

# Create a list and count the number of positive and negative elements. Ignore zeros.

# Example:

# Input: [10, -5, 20, -8, 0, 7]

# Output:

# Positive: 3

# Negative: 2


# arr = [10,-5,20,-8,0,7]
# print("Positive numbers")
# for elem in arr:
#     if elem > 0:
#         print(elem)
# print("Negative numbers")
# for elem in arr:
#     if elem < 0:
#         print(elem)




# Q3. Calculate the Average

# Create a list of numbers and calculate the average of all its elements.

# Example:

# Input: [10, 20, 30, 40]

# Output: 25.

# arr = [10,20,30,40]
# n = len(arr)
# total = 0
# for elem in arr:
#     total += elem
# print(f"mean is:",{total/n})



# Q4. Count Occurrences of an Element

# Create a list and count how many times a given number appears in it.

# Example:

# Input: [2, 4, 2, 6, 2, 8]

# Number: 2

# Output: 3

# arr = [2,4,2,6,2,8]
# count = 0
# for elem in arr:
#     if elem == 2:
#         count += 1
# print(count)




# Q5. Print Elements at Even Indices

# Create a list and print the elements present at even indices (0, 2, 4, …).

# Example:

# Input: [10, 20, 30, 40, 50, 60]

# Output: [10, 30, 50]


# arr = [10,20,30,40,50,60]
# n = len(arr)
# for i in range(len(arr)):
#     if i%2 == 0:
#       print(arr[i])



# Q6. Find the Second Largest Element

# Create a list and find the second largest distinct element without using sort() or max().

# Example:

# Input: [10, 25, 15, 40, 30]

# Output: 30


# arr = [10, 25, 15, 40, 30]

# largest = arr[0]
# second = -1

# for i in range(len(arr)):
#     if arr[i] > largest:
#         second = largest
#         largest = arr[i]
#     elif arr[i] > second and arr[i] != largest:
#         second = arr[i]

# print(second)


# Q7. Replace Negative Numbers with Zero

# Create a list and replace every negative element with 0.

# Example:

# Input: [10, -5, 20, -8, 7]

# Output: [10, 0, 20, 0, 7]



# arr = [10,-5,20,-8,7]

# for i in range(len(arr)):
#     if arr[i] < 0:
#         arr[i] = 0
# print(arr)



# Q8. Find the Sum of List Elements

# Create a list of numbers and calculate the sum of all its elements.

# Example:

# Input: [10, 20, 30, 40]

# Output: 100

# arr = [10,20,30,40]
# total = 0
# for elem in arr:
#     total += elem
# print(total)



# Q9. Find the Largest Element

# Create a list of numbers and find the largest element without using the max() function.
# Example:

# Input: [12, 45, 23, 67, 34]

# Output: 67

# arr = [12,45,23,67,34]
# largest = arr[0]
# n = len(arr)
# for i in range(len(arr)):
#     if arr[i] > largest:
#         largest = arr[i]
# print(largest)




# Q10. Reverse a List

# Create a list and reverse its elements without using the reverse() method.

# Example:

# Input: [10, 20, 30, 40, 50]

# Output: [50, 40, 30, 20, 10]

# arr = [10,20,30,40,50]
# n = len(arr)
# mid = n//2
# for i in range(mid):
#     arr[i],arr[n-i-1] = arr[n-i-1],arr[i]
# print(arr)


