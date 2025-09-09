# question 1
# store flowing words in python dictionry
# table : “a piece of furniture”,“list of facts & figures”
# cat : “a small animal”


# dictionary = {
#     "cat" : "a small animal",
#     "table" :[" piece of furniture", "list of facts  & figures "]
# }

# print(dictionary)



# quetion 2

# You are given a list of subjects for students. Assume one classroom is required for 1 subject. How many classrooms are needed by all students.
# ”python”,“java”,“C++”,“python”,“javascript”,“java”,“python”,“java”,“C++”,“C”

# subject = { "python","java","C++","python","javascript","java","python","java","C++","C"}
# print(len(subject))


# qeution 3

# WAP to enter marks of 3 subjects from the user and store them in a dictionary. Start with an empty dictionary & add one by one. Use subject name as key & marks as value.

# marks = {}

# x = int(input("Enter phy :"))
# marks.update({"phy :":x})

# x = int(input("Enter chem :"))
# marks.update({"chem :":x})

# x = int(input("Enter maths :"))
# marks.update({"maths :":x})

# print(marks)


# qeution 4
# Figure out a way to store 9 & 9.0 as separate values in the set.
#    (You can take help of built-in data types)

# values = {9,9.0}
# print(values)

# first method
# values = {9,"9.0"}
# print(values)

# second method
values = {("int",9),("float",9.0)}
print(values)

