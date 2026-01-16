def sum(x, y):
    c = x + y
    return c

def sub(x, y):
    return x - y

def div(x, y):
    return x / y

def multi(x, y):
    return x * y

def display():
    print("Wrong Input")

while True:
    x = input("Enter 1st Number: ")

    if x == '-1':
        print("Program Terminated")
        break
    elif ('a' <= x <= 'z') or ('A' <= x <= 'Z'):
        display()
        continue

    y = input("Enter 2nd Number: ")
    if ('a' <= y <= 'z') or ('A' <= y <= 'Z'):
        display()
        continue

    x1 = int(x)
    y1 = int(y)
    op = input("Enter operator: ")

    if op == '+':
        s = sum(x1, y1)
        print("Sum is:", s)
    elif op == '-':
        su = sub(x1, y1)
        print("Subtraction is:", su)
    elif op == '/':
        di = div(x1,y1)
        print("Division is:",di)
    elif op =='*':
        ml = multi(x1,y1)
        print("Multiplication is:",ml)
    else:
        print("Use valid OParation")