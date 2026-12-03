# Write a program to append five elements to an existing list.

items = input("Enter existing list elements separated by spaces: ").split()

for i in range(5):
    element = input(f"Enter element {i + 1} to append: ")
    items.append(element)

print("Updated list:", items)
