# a = input("Enter the number :")

# print(f"Multiplication table of {a}: \n")

# try :
#     for i in range(1,11):
#         print(f"{i} X {int(a)} = {int(a)*i} ")
# except:
#     print("!!!!!  Invalid Input  !!!!!")

# print("Program is end")



# except exception as e = it use for error detection here "e" is stand for erro
# except ValueError = it handle invalid input error
# except IndexError = It handle Index error

try:
    num = int(input("Enter The Index :"))
    a = [3,5]
    print(a[num])

except ValueError:
    print("!!!!! Invalid Value !!!!!")

except IndexError:
    print("!!!! Inndex Error !!!!!")