# Write a program to find common elements between two lists.

list1 = input("Enter elements of the first list: ").split()
list2 = input("Enter elements of the second list: ").split()

common = []
for item in list1:
    if item in list2 and item not in common:
        common.append(item)

print("Common elements:", common)
