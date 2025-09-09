# enter three movie name in list


# # Initialize an empty list to store names
# movie_names_list = []

# # Ask the user how many names they want to enter
# num_names = int(input("How many movie names do you want to enter? "))

# # Use a for loop to get names from the user
# for i in range(num_names):
#     name = input(f"Enter movie name {i + 1}: ")
#     movie_names_list.append(name)  # Add the name to the list

# # Print the final list of names
# print("\nThe list of movies you entered:")
# print(movie_names_list)



# second method

movie_collection = []

for i in range(3):
    movie_collection.append(input(f"Enter the your favorate movie name {i + 1} : "))

print("your Favorate movie list : \n")
print(movie_collection)