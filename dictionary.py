"""

Dictionary
1. Dictionary anoted by {culry brackets}.
2.Dictionary are combination of multiple Keys :  Values..
3.Dictionary are Mutable.
4.Dict are hetrogenous.
5. In dic KEYS will be unique but values can be DUPLICATE.
6. Dict are ordered
"""
# d = {1:10,2:20,3:30}
# print(d[2])

#d = {1:10,2:20,3:30}
#d[4] = 100 # Creating a new key :value pair which never exists
#print(d)

# d = {1:10,2:20,3:30}
# d[2] = 100

#d = {1:10,2:20,3:20}
#print(d)

# """
# d = {1:10,2:20,3:30}
# for i in d:#i -> 1
#      print(i,d[i], #1,d[1]) 


     

# #Methods in dict.

# #1. .keys():
# #d = {"Ravi" :60,"ROhan":40,"Devraj":50}  
# # print(d.keys())
   

# 2. .values()
# print(d.values())

# 3. .items()  _--> both keys and values
# print(d.items())

# 4. .pop()  --> accept key and remove both key and value.
# d.pop("Rohan")
# print(d)


# 5.  .get()  --> agar key present hai in dict so we will get value for that key either wise none or any message
# print(d.get(5,"NOT FOUND))



# 6. .update() _ --> merge two dictionaries.
# a = {1:10, 2:20,3:30}
# b = {4:40,5:50,6:60}
# a.update(b)
# print(a)

#Que. print keys
#d = {"Ravi": 70,"Abhishek":33,"Roahn":12}
#method1
# for i in d:
#     print(i)

#method2
#print(d.keys())

#method3
#for key,value in d.items():
#     print(key)



#que. Find the total of marks without using SUM().
# d = {"Ravi": 70,"Abhishek":33,"Roahn":12}
# total = 0 
# for i in d.values():  #i -> 70
#     total = total + i
# print(total)    

#que print student name who scored more than 50.
# d = {"Ravi": 70,"Abhishek":88,"Roahn":12}
# for i in d:
#     if d[i]> 50:
#         print(i)


#QUE. find the student with the highest marks.
# d = {"Ravi": 70,"Abhishek":88,"Roahn":1}
# top = 0
# highest = 0
# for name ,marks in d.items():
#     if marks > highest:     #70>0
#         highest = marks
#         top = name
# print(top,highest)        






#que add bonus 5 marks to every student.
# d = {"Ravi": 70,"Abhishek":88,"Roahn":12}
# for i in d: #i -.Ravi
#     d[i] = d[i] + 5
# print(d)    

