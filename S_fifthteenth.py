#16/10/26

# Q1. Find the Largest Value
# Given a dictionary containing numbers, find the largest value without using max().

# Example:
# Input: {'a': 10, 'b': 25, 'c': 15, 'd': 40}
# Output: 40

# d = {'a': 10, 'b': 25, 'c': 15, 'd': 40}
# largest = 0
# for i in d:
#     if d[i] > largest:
#         largest = d[i]
# print(d[i])




# Q2. Find the Smallest Value
# Given a dictionary containing numbers, find the smallest value without using min().

# Example:
# Input: {'a': 10, 'b': 25, 'c': 5, 'd': 40}
# Output: 5

# d = {'a': 10, 'b': 25, 'c': 5, 'd': 40}
# smallest = d['a']
# for i in d:
#     if d[i] < smallest:
#         smallest = d[i]
# print(smallest)


# Q3 . Count Even and Odd Values
# Count how many values in a dictionary are even and how many are odd.

# Example:
# Input: {'a': 10, 'b': 15, 'c': 20, 'd': 7}

# Output:
# Even: 2
# Odd: 2

# d = {'a': 10, 'b': 15, 'c': 20, 'd': 7}
# even_count = 0
# odd_count = 0
# for i in d:
#     if d[i]%2 == 0:
#         even_count += 1
#     else:
#         odd_count += 1
# print(even_count)
# print(odd_count)




# Q4.Sum of Even Values
# Find the sum of all even values present in a dictionary.
# Example:
# Input: {'a': 10, 'b': 15, 'c': 20, 'd': 7}
# Output: 30

# d = {'a': 10, 'b': 15, 'c': 20, 'd': 7}
# sum = 0
# for i in d:
#     if d[i]%2 == 0:
#         sum += d[i]
# print(sum)



# Q5. Find a Key with a Given Value
# Given a dictionary and a value, find the key associated with that value.

# Example:
# Input: {'a': 10, 'b': 20, 'c': 30}
# Value: 20
# Output: b

# d = {'a': 10, 'b': 20, 'c': 30}
# for i in d:
#     if d[i] == 20:
#         print(i)




# Q6.Update All Values
# Increase every value in a dictionary by 5.

# Example:
# Input: {'a': 10, 'b': 20, 'c': 30}
# Output: {'a': 15, 'b': 25, 'c': 35}

# d = {'a': 10, 'b': 20, 'c': 30}
# for i in d:
#     d[i]= d[i] +5
# print(d)   



# Q7.Count Values Greater Than a Number
# Count how many dictionary values are greater than a given number.

# Example:
# Input: {'a': 10, 'b': 25, 'c': 15, 'd': 40}
# Number: 20
# Output: 2

# d = {'a': 10, 'b': 25, 'c': 15, 'd': 40}
# count = 0
# for i in d:
#     if d[i] > 20:
#         count += 1
# print(count)



# Q8. Create a Dictionary from Two Lists
# Given two lists, create a dictionary where the first list contains keys
# and the second list contains values.

# Example:
# Keys: ['a', 'b', 'c']
# Values: [10, 20, 30]

# Output:
# {'a': 10, 'b': 20, 'c': 30}

# Keys = ['a', 'b', 'c']
# Values =  [10, 20, 30]
# d = {}
# for i in range(len(Keys)):
#     d[Keys[i]] = Values[i]
# print(d)










# Q9.Count Values Equal to a Given Number
# Given a dictionary and a number, count how many times that number
# appears as a value in the dictionary.

# Example:
# Input: {'a': 10, 'b': 20, 'c': 10, 'd': 30}
# Number: 10
# Output: 2

# d = {'a': 10, 'b': 20, 'c': 10, 'd': 30}
# count = 0
# for i  in d:
#     if d[i] == 10:
#         count += 1
# print(count)




# Q10.Count Positive and Negative Values
# Given a dictionary containing numbers, count how many values are
# positive and how many are negative.

# Example:
# Input: {'a': 10, 'b': -5, 'c': 20, 'd': -8, 'e': 7}

# Output:
# Positive: 3
# Negative: 2

# d = {'a': 10, 'b': -5, 'c': 20, 'd': -8, 'e': 7}
# positive = 0 
# negative = 0
# for i in d:
#     if d[i] > 0:
#         positive += 1
#     else:
#         negative += 1
# print("positive count:",positive)
# print("negative count:",negative)
