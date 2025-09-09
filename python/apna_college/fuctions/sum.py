def sum(n):
    if(n == 0):
        return 0
    return n + sum(n-1)

num = sum(5)
print(num)