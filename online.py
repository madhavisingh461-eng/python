# que.find the pair with given sum
# find all pairs of elements whose sum equals a given taget
# example:
# inpu: [2,4,3,5,7,8]
# target: 10
# output:
# (2,8)
# (3,7)


# arr = [2,4,3,5,7,8]
# target = 10
# n = len(arr)
# for i in range(n):
#     for j in range(i+1,n):
#         if (arr[i] + arr[j]) == target:
#             print(arr[i],arr[j])

# que. check whether a list is asublist of another list
# write a python program to check wheather all elements of one list appear consecutively in another list
# example:
# input:
# arr = [10,20,30,40,50]
# sub = [20,30,40]

# out[ut:
#     sublist found


#questions: rotate a list to the right by k positions
# write a python program to rotate a list to the right by k position using a LookupError
# example:
# input:
# arr = [1,2,3,4,5]
# k = 2

# output:
# [4,5,1,2,3]

# arr = [1,2,3,4,5]
# k = 12
# k = k%len(arr)
# for i in range(k):
#     last = arr.pop()
#     arr.insert(0,last)
# print(arr)    



# que. Find all duplicate elements
# write a python program to find all elements that appear more than once in a list.print each duplicate element only once.
# example:
# input: [1,2,3,4,1,5]
# output: [1,2]


# arr = [1,2,3,4,1,5]
# n = len(arr)
# dup = []
# for i in range(n):
#     count = 1
#     for j in range(i+1,n):
#         if arr[i] == arr[j]:
#             count += 1
#     if count > 1:
#         dup.append(arr[i])    
# print(dup)   



# Que. Merge two sorted list without using sort()
# write python program to merge two sorted lists into a singlr sorted list without using the sort()
# function or any sorting algo.
# example:
# input:
# arr1 = [1,4,7,10]
# arr2 = [2,3,8,9]

# output:
# [1,2,3,4,7,8,9,10]

# arr1 = [1,4,7,10]
# arr2 = [2,3,8,9]

# n1 = len(arr1)
# n2 = len(arr2)

# i = 0
# j = 0
# ans =[]
# while i< n1 and i < n2:
#     if arr1[i]< arr2[j]:
#         ans.append(arr1[i])
#         i += 1
#     else:
#         ans.append(arr2[j])    
#         j +=1
# while i <n1:
#     ans.apppend(arr1[i])
#     i+=1
# while j <n2:
#     ans.append(arr2[j])
#     j+= 1

# print(ans)        


#Que. Find Duplicate word in a sentence
# find all words that appear more than once.
# ignore uppercase and lowercase differences.
# input:
# "Python is easy and python is powerful and easy"
# output:
# ['python', 'is', 'easy', 'and']

# sen = "Python is easy and python is powerful and easy"
# sen = sen.lower()
# print(sen)
# words = []
# word =""

# for ch in sen:
#     if ch !=" ":
#         word += ch
#     else:
#         words.append(word)
#         word = ""
# print(words)


# #['python', 'is', 'easy', 'and', 'python', 'is', 'powerful', 'and']

# dup = []
# for i in range(len(words)):
#     count = 0
#     for j in range(len(words)):
#         if words[i] == words[j]:
#             count += 1
#         if count >=2:
#             dup.append(words[i])
# print(dup)



#Que. Group Words of a sentence by their length
Given a sentence , group all unique words by their length into a dictionary.
Ignore uppercase and lowercase

sen = "Eat sleep code and repeat code and eat clean"
sen = sen.lower()
ans = {}
words = sen.split(" ")

for word1 in words:
    l = len(word1)
    temp =[]
    for word2 in words:
        if len(word2) == 1:
            temp.append(words)
    ans[2] = temp
    print(ans)