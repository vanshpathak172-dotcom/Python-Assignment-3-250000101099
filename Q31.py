# Write a program to insert an element at a specified position in a list.

items = input("Enter list elements separated by spaces: ").split()
element = input("Enter the element to insert: ")
position = int(input("Enter the position (starting from 0): "))

if 0 <= position <= len(items):
    items.insert(position, element)
    print("Updated list:", items)
else:
    print("Invalid position.")
