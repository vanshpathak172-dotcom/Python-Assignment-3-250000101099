# Write a program to find the first and last occurrence of a character using string methods.

text = input("Enter a string: ")
character = input("Enter the character to find: ")

if len(character) != 1:
    print("Please enter exactly one character.")
else:
    print("First occurrence index:", text.find(character))
    print("Last occurrence index:", text.rfind(character))
