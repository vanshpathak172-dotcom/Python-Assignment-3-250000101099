# Write a program to create a tuple and access its elements using positive and negative indexing.

items = tuple(input("Enter tuple elements separated by spaces: ").split())

if items:
    print("Tuple:", items)
    print("First element (positive index):", items[0])
    print("Last element (negative index):", items[-1])
else:
    print("The tuple is empty.")
