# map , filter and reduce function use in python for to perform operation on the itraters like list, tuple etc 
# syntax   map(function_name, itrator)

# MAP

# def cube(x):
#     return x*x*x

# print(cube(2))

l = [1,2,3,4,5]
new_list = []

# for items in list :
#     # new_list.append(items)
#     new_list.append(cube(items))
#     print(new_list)


# new_list = list(map(cube,l))
new_list = list(map(lambda x : x*x*x,l))
print(new_list)



# FILTER

def filter_function(a):
    return a > 2

newl = list(filter(filter_function,l))
print(newl)
 

# for to use reduce we have to import it from functools

from functools import reduce
number = [1,2,3,4,5]
sum = reduce(lambda x,y : x + y , number)
print(sum) 
