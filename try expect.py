#try:
#    number = int(input("Enter a number: "))
#    print(number)
#except:
#    print("Invalid Input")


try:
    value = 10 / 0
except ZeroDivisionError:
    print("Divide by Zero")
except ValueError:
    print("Invalid input")
else:
    number = int(input("Enter a number: "))
    print(number)




