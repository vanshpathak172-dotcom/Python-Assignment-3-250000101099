# Write a program to check whether two strings are equal, ignoring their case.

first = input("Enter the first string: ")
second = input("Enter the second string: ")

if first.casefold() == second.casefold():
    print("The strings are equal.")
else:
    print("The strings are not equal.")
