# def average (a, b, c=1):
#     print('Average of Number :', (a+b+c)/3)

# average(a=1, b=2)


def average( *numbers):
    print("type of number :",type(numbers))
    sum = 0
    for i in numbers :
        sum = sum + i
        print("Average of multiple number :",sum/len(numbers))

average (2,4,5,6)

def name(**name):
    print(type(name))
    print("Hello",name["fname"],name["mname"],name["lname"])

name(lname="bhuchana" , fname = "jadhu", mname = "jhons")

