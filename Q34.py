# Write a program to delete an element from a specified index using pop().

items = input("Enter list elements separated by spaces: ").split()
index = int(input("Enter the index to remove: "))

if -len(items) <= index < len(items):
    removed = items.pop(index)
    print("Removed element:", removed)
    print("Updated list:", items)
else:
    print("Invalid index.")
