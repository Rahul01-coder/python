# Practice Excercise:

# 1. Create an empty list called fruits_list.
# 2. Add "apple", "banana", "orange", "grape", and "mango" to the fruits_list.
# 3. Print the first, last, and second & third fruits in the list using slicing.
# 4. Print the number of fruits in the list.
# 5. Replace the third fruit with "pear" in the list.
# 6. Check if "apple" is present in the fruits_list and print the result.
# 7. Remove "banana" and the last fruit from the list.
# 8. Create another list additional_fruits with "watermelon" and "kiwi", then concatenate it with fruits_list.
# 9. Sort the fruits_list in alphabetical order.
# 10. Count the number of times "kiwi" appears in the fruits_list.

fruits_list = ["apple","banana", "orange", "grape","mango"]
print(fruits_list[0])
print(fruits_list[1])
print(fruits_list[2])
print(fruits_list[-1])

for i in range(0, len(fruits_list)):
    print(f"{i+1} = {fruits_list[i]}")

fruits_list[2] = "pear"
print(fruits_list)

if "apple" in fruits_list:
    print("yes Apple present in fruit_list")
else:
    print("no Apple present in fruit_list")

fruits_list.remove("banana")
fruits_list.pop()
print(fruits_list)

additional_fruits = ["watermelon","kiwi"]

fruits_list.extend(additional_fruits)
print(fruits_list)

fruits_list.sort()
print(fruits_list)

print(fruits_list.count("kiwi"))


