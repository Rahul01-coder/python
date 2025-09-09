x = int(input('Enter the number :'))

match x :
    case 0:
        print('X is Zero')
    case 4:
        print('X is 4')
    case _ if x != 90:
        print('X is Not 90')
    case _ if x != 80:
        print('x is not 80')
    case _ :
        print(x)