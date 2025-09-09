
# lists create by square brakets 
# separeted by comma
# we can store different type of element in list like : int,float,char  in same listk


# marks = [78.4,67.7,85.4,12.3,67.4]
# print(marks)
# print('type of marks : \t',type(marks))
# print("length of marks list : \t",len(marks))
# print(marks[0])
# print(marks[1])

# student = ["karan", 95.5, 19, "Delhi"]
# print(student)

# # string = immutable
# # list = mutable
# student[0] = "Arjun"
# print(student)


# # slicing
# marks = [75, 98, 87, 83, 60]
# print(marks[1:4])
# print(marks[:4])     # consider 0 index initial
# print(marks[1:])      # consider length of list k
# print(marks[1:4])
# print(marks[-3:-1])


# list specific method

list = [4,3,5,1]
list.append(6)
# print(list.append())
# print(list.sort())  #does't return anything return none value
list.sort()
print(list)
list.sort(reverse = True)
print(list)
list.reverse()
print(list)
list.insert(1,9)  # insert(index,element)
print(list)
list.remove(1)  # remove element from first index
print(list)
list.pop(3) # delete elememt from specific index  pop(index_value)
print(list)