# Write a program to create two sets and perform union, intersection, difference and symmetric difference operations.

set1 = set(map(int, input("Enter integers for the first set: ").split()))
set2 = set(map(int, input("Enter integers for the second set: ").split()))

print("Union:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference (first - second):", set1 - set2)
print("Symmetric difference:", set1 ^ set2)
