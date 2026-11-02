"""
data types:
1. numbers(int,float,complex)
2. strings ("abc")
3.boolean(True,False(0,1))

"""

 
#data structures.
"""
  list
1.Square Brackets --> List[]
2. heterogeneous data structures(a list can store different data types(int,float,bool,string))
3. list allows storing duplicate values.
4. list are ordered -- because they have indexing and indexing starts from 0.
5.list are mutable --> we can change can value anytime and anywhere


"""
#marks = [] #emty list

# marks = [50,40,63,74,85,66,22,64,"abhishek",3.14,True, 2+1j]   # by indexing we can access any element of list.
# print(marks[3])


# marks = [50,40,64,90,"abhishek",3.14,68]      #marks[3] --> "modiji"
# marks[3] = "modiji"
# print(marks)

# Traversing --> visiting each element and printing them

# a = [10,20,30,40,50]
# for i in a:
#     print(i)




"""
agar kisi keyword ke aage "." nahi laga that is function

agar "." laga ho to methods

"""

# #methods  in list
# #1.  .append()   --> add the value at last of the list.
# marks = [10,20,30,40,50]
# marks.append(90)
# print(marks)



# #2.  .extend()
# marks2 = [70,80,90]      #marks2 k piche marks add krvana hai.
# marks2.extend(marks)

# print(marks2)

# #3.  .insert(index,value)    #it take 2 values.
# marks.insert(3,90)
# print(marks)

# #4.  .remove()  --> remove any value from the list
# a = [10,20,30,40,50,]
# a.remove(10)
# print(a)

# #5. .pop()  --> remove any value basis on the index   if index not given   .pop()  the default last value
# a = [10,20,30,40,50]
# a.pop(3)
# print(a)

# #6.  .clear()  --> removes every element and givess empty list.
# a = [10,20,30,40,50]
# a.clear()
# print(a)

# #7.  del() --> removes list from the memory
# a = [10,20,30,40,50]
# del a
# print(marks)
# print(a)




"""
shallow copy

a = [1,2,3,4,5]
b = a.copy()  #Deep copy
b[3] = 100
print(a)
print(b)

"""

# l = [10,20,30,40,50,60,70,80]
# for i in l:
#     print(i)


# print(len(l))

# for i in range(len(l)):    #
#     print(i,l[i])


#print the list in reverse order.
# l = [10,20,30,40,50,60,70,80]
# for i in range(len(l)-1 ,-1,-1):
#     print(l[i])
 



# l = [10,20,30,40,50,60,70,80]
# l2 =[] #[80,70,-----]

# for i in range(len(l)-1,-1,-1):
#     l2.append(l[i])
#     # l2.insert(l(l2),l[i])


# print(l2)




#que. print the list elemnets in reverse order
#reverse the list using the two pointer approach



# arr = [10,20,30,40,50]
# n = len(arr)
# mid = n//2
# for i in range(mid):
#     arr[i], arr[n-i-1] = arr[n-i-1],arr[i]
#print(arr)



#que. print positive and negative elemnets of a list 
#print positive and negative elements separately
#input  = [10,-5.20,-3,0,8]


# arr = [10,-5,20,-3,0,8]
# print("Positive numbers:")
# for elem in arr:
#     if elem>0:
#         print(elem)

# print("negative: ")
# for elem in arr:
#     if elem<0:
#         print(elem)      



#que. mean of list element
#calcualte the average of all elements in a list.
#example:
# input: [10,20,30,40]
# output: mean = 25.0

# list = [10,20,30,40]
# n = len(list)
# total = 0
# for elem in list:
#     total += elem
# print(f"mean is: {total/n}")    



#que. find the greatest element and its index
#find the greatest elememnt and print its index
#example:
# input: [2,96,69,77,145,20]
# output: Max element = 145

# arr = [2,96,69,77,145,20]
# max = arr[0]
# index  = 0
# for i in range(len(arr)):
#     elem = arr[i]
#     if elem > max:
#         max = elem
#         index = i
# print(f"max is {max} at index {index}")        



#que. find the missing number
# a list contains numbers from 1 to N, but one number is missing. write a program to find the missing number
# example:
# input : [1,2,4,5]
# output: missing number 3

# arr = [1,2,4,5]
# n = len(arr)
# og_n = n+1
# og_sum = ((og_n)*(og_n +1))//2
# real_sum = 0
# for elem in arr:
#     real_sum += elem
# missing = og_sum - real_sum
# print(missing)    





#que. check whether a list is sorted or not 
# check if the list elements are arranged in ascending order.
# example
# input: [ 10,20,30,40,50]
# output: list is sorted

# arr = [10,20,30,40,50]
# is_sorted = True
# n = len(arr)
# for i in range(0,n-1):
#     if arr[i] > arr[i+1]:
#         is_sorted = False
#         break

# if is_sorted:
#     print("list is sorted")

# else:
#     print("list is unsorted")        




 
# palindromic list
# check whether the list reads the same from front and back
# example:
# input: [2,3,15,15,3,2]
# output: Palindromic list


# arr = [2,3,15,15,3,2]
# n = len(arr)
# is_palindrome = True
# for i in range(n//2):
#     if arr[i] != arr[n-i-1]:
#         is_palindrome = False
#         break
# if is_palindrome:
#     print("list is palindrome")
# else:
#     print("list is not palindrome")   
