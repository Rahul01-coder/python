a = input("Enter the Number Btween 5 and 9 :")

if (a.lower() == "quit"):
    pass
elif (a.isalpha()):
    raise TypeError("Enter the integer Number :")
elif (int(a) < 5 or int(a) > 9):
    raise ValueError("Must enter value between 5 and 9 :")
else:
    print("Your input is Excelent !!!! :",int(a))