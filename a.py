# print("Joy bro\n")

# adj=["alvarez","messi","romero","mac"]
# print("player :",adj)

# adj.append('de paul')
# print("player :",adj)

# adj.remove('mac')
# print('mac is injured, it remove',adj)

# adj.sort()
# print(adj)

# snacks = ["Chips", "Cake", "Soda", "Pizza"]
# print("1st snacks :",snacks[0])
# print("LAst is",snacks[-1])

# snacks[2]="Juice"
# print(snacks)

# last_snack = snacks.pop()
# print(snacks)
# print(last_snack)

# snacks.clear()
# print("After clearing:", snacks)


# party_bags = [
#     ["Chips", "Cookies"],
#     ["Cake", "Juice"],
#     ["Soda", "Pizza"]
# ]

# for bag in party_bags:
#     print(bag)

# for bag in party_bags:
#     for items in bag:
#         print(items)

                           #function



# def converter(x):
#     return 60 * x

# x = int(input("Enter hour: "))
# minutes = converter(x)
# print("Minutes is :", minutes)




# def converter(x,y):
#     return x * y

# x = int(input("Enter hour: "))
# y = int(input("Enter Y : "))
# minutes = converter(x,y)
# print("Minutes is :", minutes)


                       # calculator build with function

import math
def sum(x,y):
    return x + y
def sub(x,y):
    return x-y
def mul(x,y):
    return x*y
def div(x,y):
    return x/y
def pow(x,y):
    return math.pow(x,y)
def display():
    print("Wrong Input")
while True:
    x= input('Enter First number: ')
    if x=='-1':
        print("Program Terminated")
        break
    elif('a'<=x <= 'z') or ('A'<= x <='Z'):
      display()
      continue
    y =input("Enter 2nd number :")
    if ('a'<=x <= 'z') or ('A'<= x <='Z'):
      display()
      continue
    x1=int(x)
    y1=int(y)
    op= input("Enter Operator (+,-,*,/,^) : ")
    if op=='+':
        s=sum(x1,y1)
        print("Sum is ",s)
    elif op =='-':
        su=sub(x1,y1)
        print("SUb is :",su)
    elif op=='*':
        mu=mul(x1,y1)
        print('Multiplication is : ',mu)
    elif op=='/':
        di=(x1,y1)
        print("Division is :",div)
    elif op=='^':
        po = pow(x1,y1)
        print("Power is :",po)
    else:
        print("Enter Valid Oparator")