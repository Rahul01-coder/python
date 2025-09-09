# niral function

# marks = [45,23,54,98,58,92,2,1]

# index = 0
# for mark in marks :
#     print(mark)
#     if (index == 3):
#         print("well done ! , rahul")
#     index += 1


# enumerator function
marks = [45,23,54,98,58,92,2,1]

for index, mark in enumerate(marks) :
    print(mark)
    if (index == 3):
        print("well done ! , rahul")



# enumerator function start with specific function
marks = [45,23,54,98,58,92,2,1]

for index, mark in enumerate(marks,start = 1) :
    print(mark)
    if (index == 3):
        print("well done ! , rahul")


# different example of enuarator function


l1 = ["eat", "sleep", "repeat"]

# printing the tuples in object directly
for ele in enumerate(l1):
    print (ele)

# changing index and printing separately
for count, ele in enumerate(l1, 100):
    print (count, ele)

# getting desired output from tuple
for count, ele in enumerate(l1):
    print(count)
    print(ele)