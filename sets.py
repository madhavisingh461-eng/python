#Sets
#1. sets are annoted by {} or set()
# s = {}
# s = set()#empty set
# print(type(s))

#2. sets store only unique elemts and removes duplicate ones

# s = {1,1,2,2,3,4,5}
# print(s)

#3.sets are unorderd that means its no indexing in set
#4.sets are hetrogenous
# 5. sets are semi - mutable.
#LIST TO SET
# l = [1,1,2,3,4,5]
# print(set(l))

#SET METHOD.
#add() -> add an element to set
# s = {1,2,3,4}
# s.add(5)

#2.   .remove() -> remove an element if the element didn't exists we will get an
#KEYERROR

# s.remove(100)
# print(s)

#3.   .discard() -> will not show any error if the element
#is not present in sets.
# s.discard(100)
# print(s)


#SET OPERATION
# s1 ={1,2,3,4}
# s2 ={4,5,6,7,8}
# #1.  .union ()
# #merege both the sets.
# print(f"UNION ->{s1.union(s2)}")
