A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

union= A.union(B)
print("Union is :", union)

intersection = A.intersection(B)
print("Intersection is :", intersection)

differenceAB = A.difference(B)
print("Difference of (A - B) is :", differenceAB)

differenceBA = B.difference(A)
print("Difference of (B - A) is :", differenceBA)
