# Write a program to find the index of a specified element in a list.

items = input("Enter list elements separated by spaces: ").split()
element = input("Enter the element to find: ")

if element in items:
    print("Index:", items.index(element))
else:
    print("Element not found.")
