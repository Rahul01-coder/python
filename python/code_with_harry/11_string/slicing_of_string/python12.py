# string slicing

names = "Raftaar,Rahul"

"""
index ka use karke specific word print kar sakte hai
(n = 0 to n= n-1 ) is logic se print karta hai
"""   
print(names[0:7])

length = len(names)
print(length)

fruit = "mango"
print("mango is a", len(fruit),"letter word")

fruit = "Mango"
mangoLen = len(fruit)
print(mangoLen)
# print(fruit[0:4]) # including 0 but not 4
# print(fruit[1:4]) # including 1 but not 4
# print(fruit[:5]) # automatic zero consider karega
# print(fruit[0:-3])
# print(fruit[:len(fruit)-3])
print(fruit[-1:len(fruit) - 3]) # negative indexing me vo string length me se minus karega
print(fruit[-3:-1])

# Quick Quiz:
# nm = "Harry"
# print(nm[-4:-2])
# @codewithharry
