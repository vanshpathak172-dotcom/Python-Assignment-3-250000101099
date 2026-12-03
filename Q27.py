# Write a program to access the first, last and middle elements of a list.

items = input("Enter list elements separated by spaces: ").split()

if items:
    print("First element:", items[0])
    print("Last element:", items[-1])
    print("Middle element:", items[len(items) // 2])
else:
    print("The list is empty.")
