
# all variable which are located in the class are also known as "Attribute"
class Student:
    college_name = "Apnacollege"    # class Attribute
    name = "Anonymous"  #  obj attr >  class attr
    
    @staticmethod  # decorator , when we use this then we don't use self keyword in side function parameter
    def hello():
        print("Jay shree ram")
    #  -> defalt constructor 
    def __init__(self,name,marks):
        pass

    #  -> parameterized constructor
    def __init__(self,name,marks):   # instance(object) Attribute
        self.name = name
        self.marks = marks
        print("adding new student in database...")

s1 = Student("Raftaar",94)
print(s1.name,s1.marks)

s1.hello()

s2 = Student("Arjun",93)
print(s2.name,s2.marks)
print(s2.college_name)
