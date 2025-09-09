a = int(input("Enter the number between 5 to 9 :"))

if (a < 3 or a > 9):
    raise ValueError("Value should be between 5 and 9")