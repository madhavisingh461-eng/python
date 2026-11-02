#12/10/26

# **Q1. Separate Even and Odd Numbers**

# Create a list of integers and separate the even and odd numbers into two different lists.

# **Example:**

# - Input: [1, 2, 3, 4, 5, 6]
# - Output:
#     - Even: [2, 4, 6]
#     - Odd: [1, 3, 5]

# arr = [1,2,3,4,5,6]
# even = []
# odd = []
# for i in arr:
#     if i%2 == 0:
#         even.append(i)
#     else:
#         odd.append(i)
# print(f"Even numbers:",even)
# print(f"Odd numbers:",odd)




# **Q2. Remove Duplicates**

# Create a list and remove duplicate elements without using set().

# **Example:**

# - Input: [1, 2, 3, 2, 4, 1, 5]
# - Output: [1, 2, 3, 4, 5]


# arr = [1,2,3,2,4,1,5]
# new_list = []
# for i in arr:
#     if i not in new_list:
#         new_list.append(i)
# print(new_list)





# **Q3. Find the Index of an Element**

# Create a list and find the index of a given element without using the index() method.

# **Example:**

# - Input: [10, 20, 30, 40, 50]
# - Element: 30
# - Output: 2


# arr =[10,20,30,40,50]
# index = 0
# for i in range(len(arr)):
#     if arr[i] == 30:
#         print(i)



# **Q4. Swap First and Last Elements**

# Create a list and swap its first and last elements.

# **Example:**

# - Input: [10, 20, 30, 40, 50]
# - Output: [50, 20, 30, 40, 10]


## By two pointer method.
# arr = [10,20,30,40,50]
# n = len(arr)
# mid = n//2
# for i in range(mid):
#     arr[i],arr[n-i-1] = arr[n-i-1],arr[i]
# print(arr)




# **Q5. Find the Second Smallest Element**

# Find the second smallest distinct element without using sort() or min().

# **Example:**

# - Input: [15, 5, 20, 8, 12]
# - Output: 8

# arr = [15,5,20,8,12]
# largest = arr[0]
# second = -1
# for i in range(len(arr)):
#     if arr[i] > largest:
#         second = largest
#         largest = arr[i]
#     elif arr[i] > second and arr[i] != largest:
#         second = arr[i]
# print(second)




# **Q6. Multiply All Elements**

# Create a list and calculate the product of all its elements.

# **Example:**

# - Input: [2, 3, 4, 5]
# - Output: 120

# arr = [2,3,4,5]
# product = 1
# for i in arr:
#     product *= i
# print(product)





# **Q7. Count Numbers Greater Than a Given Value**

# Create a list and count how many elements are greater than a given number.

# **Example:**

# - Input: [10, 25, 15, 40, 30]
# - Number: 20
# - Output: 3

# arr = [10,25,15,40,30]
# count = 0
# for elem in arr:
#     if elem > 20:
#         count += 1
# print(count)






# **Q8. Count Numbers Smaller Than a Given Value**

# Create a list and count how many elements are smaller than a given number.

# **Example:**

# - Input: [10, 25, 15, 40, 30]
# - Number: 20
# - Output: 2

# arr = [10,25,15,40,30]
# count = 0
# for elem in arr:
#     if elem < 20:
#         count += 1
# print(count)


# **Q9. Merge Two Lists**
# Merge two lists into a single list without using the + operator.

# **Example:**

# - Input: [1, 2, 3] and [4, 5, 6]
# - Output: [1, 2, 3, 4, 5, 6]

# l1 = [1,2,3]
# l2 = [4,5,6]
# for i in l2:
#     l1.append(i)
# print(l1)


# **Q10. Print Elements at Odd Indices**

# Print all elements present at odd indices (1, 3, 5, …) of a list.

# **Example:**

# - Input: [10, 20, 30, 40, 50, 60]
# - Output: [20, 40, 60]

# arr = [10,20,30,40,50,60]
# n = len(arr)
# for i in range(len(arr)):
#     if i%2 != 0:
#         print(arr[i])