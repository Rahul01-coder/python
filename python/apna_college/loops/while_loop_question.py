#quetion  1

# i = 1
# while i <= 100:
#     print(i)
#     i += 1


# quetion 2 

# i = 100
# while i >= 1:
#     print(i)
#     i -= 1


# quetion 3 print table of n numbers
# n = int(input("enter the number for table :"))
# i = 1
# while i <= 10: 
#     print(f"{n} X {i} =",n*i)
#     i += 1


# quetion 4
# i = 1
# while i <= 10:
#     print(i*i)
#     i += 1


# qeution 5 
# s = [1,4,9,16,25,36,49,64,81,100]
# i = 0
# while i < len(s):
#     print(s[i])
#     i += 1

# question 6
s = (1,4,9,16,25,36,49,64,81,100)
i = 0
x = int(input("enter value for search :"))
while i < len(s):
    if(x == s[i]):
        print("number present in given tuple :")
        break
    else:
        print("finding...")
    i += 1

