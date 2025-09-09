tup = (1,2,3,545,34,"Raftaar",True,34,12)
print(type(tup),tup)
print(len(tup))
print(tup[0])
print(tup[1])
print(tup[3])
print(tup[5])

tup2  = tup[1:4]
print(tup[-5:-1])
print(tup[-6:-1:2])

if 545 in tup:
    print("545 present in tuple :")
else :
    print("Not present in tuple :")