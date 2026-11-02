#15/10/26
# **Q1. Create a Dictionary**

# Create a dictionary containing your name, age, and city. Print the dictionary.

# **Example Output:**

# {'name': 'Rahul', 'age': 20, 'city': 'Bhopal'}


# d = {'name': 'Rahul', 'age': 20, 'city': 'Bhopal'}
# print(d.items())


# **Q2. Access a Value**

# Given a dictionary, print the value associated with the key "name".

# **Example:**

# - Input: {'name': 'Rahul', 'age': 20, 'city': 'Bhopal'}
# - Output: Rahul

#d = {'name': 'Rahul', 'age': 20, 'city': 'Bhopal'}
#print(d["name"])



# **Q3. Add a New Key-Value Pair**

# Add a new key "course" with value "Python" to the given dictionary.

# **Example:**

# - Input: {'name': 'Rahul', 'age': 20}
# - Output: {'name': 'Rahul', 'age': 20, 'course': 'Python'}

# d = {'name': 'Rahul', 'age': 20}
# d["course"] = "Python"
# print(d)


  #   OR

# d = {'name': 'Rahul', 'age': 20}

# b = {'cousre': 'Python'}
# d.update(b)
# print(d)


# **Q4. Update a Value**

# Update the age of a person to 21.

# **Example:**

# - Input: {'name': 'Rahul', 'age': 20}
# - Output: {'name': 'Rahul', 'age': 21}

# d = {'name': 'Rahul', 'age': 20}
# d["age"] = 21
# print(d)


# **Q5. Delete a Key**

# Remove the key "city" from the dictionary.

# **Example:**

# - Input: {'name': 'Rahul', 'age': 20, 'city': 'Bhopal'}
# - Output: {'name': 'Rahul', 'age': 20}

# d = {'name': 'Rahul', 'age': 20, 'city': 'Bhopal'}
# d.pop("city")
# print(d)


# **Q6. Check if a Key Exists**

# Check whether the key "age" exists in the given dictionary.

# **Example:**

# - Input: {'name': 'Rahul', 'age': 20}
# - Output: Key exists

# d = {'name': 'Rahul', 'age': 20}
# for i in d:
#     if i == "age":
#         print("key exists")



# **Q7. Print All Keys**

# Print all the keys present in a dictionary using a loop.

# **Example:**

# - Input: {'name': 'Rahul', 'age': 20, 'city': 'Bhopal'}
# - Output:
# name
# age
# city

# d = {'name': 'Rahul', 'age': 20, 'city': 'Bhopal'}
# print(d.keys())


# **Q8. Print All Values**

# Print all the values present in a dictionary using a loop.

# **Example:**

# - Input: {'name': 'Rahul', 'age': 20, 'city': 'Bhopal'}
# - Output:
# Rahul
# 20
# Bhopal

# d = {'name': 'Rahul', 'age': 20, 'city': 'Bhopal'}
# print(d.values())

# **Q9. Count Key-Value Pairs**
# Count the total number of key-value pairs in a dictionary without using len().

# **Example:**

# - Input: {'a': 10, 'b': 20, 'c': 30}
# - Output: 3

# d = {'a': 10, 'b': 20, 'c': 30}
# count = 0
# for key in d:
#     count += 1
# print(count)



# **Q10. Calculate the Sum of Values**

# Calculate the sum of all numerical values in a dictionary using a loop.

# **Example:**

# - Input: {'a': 10, 'b': 20, 'c': 30}
# - Output: 60

# d = {'a': 10, 'b': 20, 'c': 30}
# sum = 0
# for i in d:
#     sum += d[i]
# print(sum)


