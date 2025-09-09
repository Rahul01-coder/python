a = 3
b = 3
print(a is b) # compare exact location in memory
print( a == b) # compare value of the variable

# when we give immutable variable to campare then it give true because immutable are constant in the memory it can't change that whay it store at the same place in the memory although we create multiple variable all store at the same location
# mmutable variable give flase in is operator beacuse value is same but it can change any time 

c = [1,2,3]
d = [1,2,3]
print(a is b)
print(a == b)