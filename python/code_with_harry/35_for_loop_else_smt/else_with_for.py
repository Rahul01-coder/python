# for i in range(5):
#     print(i)
# else:
#     print("no more i ")  # for and while loop ke sath "else" statement use kar sakte hai



# loop ke sath "else" statement tabhi work karega jab loop completely sucessfuly exicute hoga
# agar loop bhich me se break kiya to "else" statement run nahi hoga
# for i in range(6):
#     print(i)
#     if i==4:
#         break
# else:
#     print("no more i ")  # for and while loop ke sath else statement use kar sakte hai



# 'else' with while loop
i=0

# while i < 7:
#     print(i)
#     i = i + 1
# else:
#     print("no more i")

# while i < 7:
#     print(i)
#     i = i + 1
#     if i == 6:
#         break
# else:
#     print("no more i")

for x in range(5):
    print ("iteration no {} in for loop".format(x+1))
else:
    print ("else block in loop")
print ("Out of loop")