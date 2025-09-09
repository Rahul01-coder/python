# method is that function which are located in the class 

class Student:
    college_name = "Apnacollege"  
    name = "Anonymous"  

    #  -> parameterized constructor
    def __init__(self,name,marks):  
        self.name = name
        self.marks = marks
        print("adding new student in database...",self.name)

    def welcome(self):
        print("Welcome students ")

    def get_marks(self):
        return self.marks

s1 = Student("Raftaar",94)
# print(s1.name,s1.marks)

s1.welcome()
print(s1.get_marks())


