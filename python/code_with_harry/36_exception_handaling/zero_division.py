
try:
    numarator = int(input("Enter the numrator :"))
    Dinominator = int(input("Enter the Dinominator :"))
    print(f"Dvision : {numarator/Dinominator}")

except ValueError:
    print('Invalid input')
except ZeroDivisionError:
    print("Can't devided by zero :")