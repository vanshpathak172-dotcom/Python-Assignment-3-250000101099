# Write a program to demonstrate tuple immutability and create a modified tuple using concatenation.

original = (10, 20, 30)
print("Original tuple:", original)

try:
    original[0] = 100
except TypeError:
    print("Tuples are immutable; their elements cannot be changed.")

modified = (100,) + original[1:]
print("Modified tuple created using concatenation:", modified)
