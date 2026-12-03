# Write a program to demonstrate tuple concatenation, repetition and slicing.

tuple1 = tuple(input("Enter first tuple elements separated by spaces: ").split())
tuple2 = tuple(input("Enter second tuple elements separated by spaces: ").split())

print("Concatenation:", tuple1 + tuple2)
print("Repetition:", tuple1 * 2)
print("Slicing of first tuple:", tuple1[1:])
