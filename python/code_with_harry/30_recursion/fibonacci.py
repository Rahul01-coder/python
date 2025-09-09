def fibonacci(n):
    if (n == 0 or n == 1):
        return n
    else:
        return ( fibonacci(n-1) + fibonacci(n-2) )
        

a = int(input("Enter the number for fibonacci : "))
if(a <= 0):
    print("Please Enter the positive number :")
else:
    print("Fibonacci sequence : \t \t")
    for i in range(a):
        print(fibonacci(i))
