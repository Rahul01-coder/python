
# this 3 inverted comma is not comment it is doc string

def square(n): # doc string (function,module,class) name ke just niche hogi to hii print hogi nahi to none value aayegi
    '''Takes number n , and return square of it'''
    print(n*n)

square(5)
print(square.__doc__)  # .__doc__ ka use karke ham doc string ko show kar saakte hai