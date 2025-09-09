s1 = {1,2,3,4,6,7}
s2 = {3,6,8,9}
print(s1.union(s2)) # Add two set
print(s1,s2) # s1 s2 change nahi hoga
s3 = s1.update(s2) # s2 ke element s1 me add kar dega 
print(s3)
print(s1.intersection(s2))
print(s1.intersection_update(s2))
print(s1.symmetric_difference(s2))
print(s1.difference(s2))

# add() for add element
# remove / discard()  for remove element
# pop() randomly remove element
# del() delete entier set
# clear() this method onlt delete all element in the set 