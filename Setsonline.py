"""s = {} #empty - dict

s = {10,20,30,40,50}
print(type(s))
#you can only store hashable values inside set

print(hash(12345))

s = {10,"hello",(1,2,3),12.5,True,print()}
"""

#unordered nature # no indexing , no slicing
# s = {10,40,50,20,60,80}
# print(s)

#you cannot have duplicate values.
# s = {10,20,20,10,30,30,30,10,30,20}
# print(s)


# a = [12,12,12,34,34,6,7,7,8,0,7,4,3,2]
# s = set(a)
# print(s)


#traversing on the set. ----> loop chala skte hain ek only .
#no indexing as undordered.
# s = {12,34,56,12,12,78,23}

# for i in s:
#     print(i)



# s = {10,20,30,40,50}
# s.add(70)
# s.clear()
# print(s)


s1 = {10,20,30,40}
s2 = {30,40,50,60}
# #print(s2.difference(s1))  #or  s2 - s1

# #print(s1 & s2)


# s1.pop()
# print(s1) 



#print(s1 ^ s2) # symetric difference..

print(s1 | s2) #union 