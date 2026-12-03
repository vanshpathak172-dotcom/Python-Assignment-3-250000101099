# Write a program to check whether a given string starts and ends with a particular character.

text = input("Enter a string: ")
character = input("Enter the character to check: ")

if len(character) != 1:
    print("Please enter exactly one character.")
else:
    print("Starts with character:", text.startswith(character))
    print("Ends with character:", text.endswith(character))
