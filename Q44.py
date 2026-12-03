# Write a program to copy one list into another and demonstrate the difference between copy() and direct assignment.

original = input("Enter list elements separated by spaces: ").split()

copied_list = original.copy()
assigned_list = original

copied_list.append("copy_only")
assigned_list.append("assignment_change")

print("Original list:", original)
print("List made with copy():", copied_list)
print("List made by direct assignment:", assigned_list)
print("Direct assignment refers to the same list:", original is assigned_list)
