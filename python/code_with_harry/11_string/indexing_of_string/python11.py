# string single or double inverted comma me likh sakte hai
name = 'Raftaar'
friend = 'Krishna'
anotherFriend = 'babar'

# multiple line string ke liye triple ( single or double ) inverted comma ka use karenge
apple = '''He said, 
Hi Harry
hey I am good
"I want to eat an apple'''
print("Hello, " + name)
# print(apple) 

#index of string
print(name[0])
print(name[1])
print(name[2])
print(name[3])
print(name[4])

# shortcut using for loop
# print(name[5]) # Throws an error
print("Lets use a for loop\n")
for character in apple:
    print(character)