# use dictionary to create menu of hotel

menu = {
    'pizza': 40,
    'pasta': 50,
    'burger': 60,
    'salad': 70,
    'coffee': 80,
}

#greet
print("Welcome to Python Resturant \n")

print("Pizza :  Rs. 40\nPasta :  Rs. 50\nBurger:  Rs. 60\nSalad :  Rs. 70\nCoffee:  Rs. 80")

#total_order (80 + 50 = 130)
total_order = 0

item_1 = input("Enter the name of item you want to order :")
if item_1.lower() in menu:
    total_order += menu[item_1]
    print(f"Your item {item_1} have been added to your order ")
else :
    print(f"Order item {item_1} is not available yet :")

another_item = input("Do you want to add another item (yes/no) ?")

if another_item == "yes":
    item_2 = input("Enter the name of second item :")
    if(item_2.lower() in menu):
        total_order += menu[item_2]
        print(f"Item 2{item_2} has been added to the order :")
    else:
        print(f"order item {item_2} is not available :")


print(f"The total amount of item is to pay {total_order} Rs. ")