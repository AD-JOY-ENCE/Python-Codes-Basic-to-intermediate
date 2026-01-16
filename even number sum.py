print("sum of even numbers")
sum_even = 0
for num in range(1, 101):
    if num % 2 == 0:
        sum_even += num

print("Sum of even numbers between 1 and 100 is:", sum_even)