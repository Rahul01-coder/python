# marks = [3,4,5,6,"Raftaar",True]
# print(type(marks))
# print("marks of students1",marks[0])
# print("marks of students2",marks[1])
# print("marks of students3",marks[2])
# print("marks of students4",marks[3])

# Negative indexing
# print(marks[-2])

# Any element is present or not in the list
# if 7 in marks:
#     print("yes")
# else:
#     print("no")

# if "Raftaar" in marks:
#     print("yes")
# else:
#     print("No")

# if "raf" in "raftaar": # if any letter is present or not in the string of list
#     print("Yes")
# else:
#     print("No")


# slicing
# print(marks)
# print(marks[:])
# print(marks[1:5])
# print(marks[1:-1])
# print(marks[1:-1:2]) # start,end,jump


# List comprehensive

# lst = [i for i in range(4)] # first 'i' denfine logic use for loop for create list
# print(lst)

lst = [i*i for i in range(10)] # first 'i' denfine logic use for loop for create list
print(lst)

lst = [i*i for i in range(10) if (i%2==0)] # we can also add condition for enter selected item in list
print(lst)