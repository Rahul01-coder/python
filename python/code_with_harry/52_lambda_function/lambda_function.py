# lambda function is a anonymous function in python
# anonymous - >  anonymous means that type of function which have no name. only a syntex

# example of lambda function
double = lambda x : x * 2
cube = lambda x: x * x * x
avg = lambda x, y, z: (x + y + z) / 3

print(double(5))
print(cube(5))
print(avg(3, 5, 10))



#  we can pass function as a argument
def apply(fx , value):
    return 2 + fx(value)

print(apply(double,2))

