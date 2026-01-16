def ex(base, power):
    result = 1
    for index in range(power):
        result = result * base
    return result
base = int(input("Enter the base: "))
power = int(input("Enter the power: "))
result = ex(base, power)
print(result)
