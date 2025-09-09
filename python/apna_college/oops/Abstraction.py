# Abstraction is hiding the implementation of the class and show only essential information or feature

class Car:

    def __init__(self):
        self.acc = False
        self.brk = False
        self.cluch = False

    def start(self):
        self.acc = True
        self.brk = True
        self.cluch = True
        print("Car is started Now you can drive your car cangratulation")  # only print this line hide all above information is known as Abstraction


c1 = Car()
c1.start()