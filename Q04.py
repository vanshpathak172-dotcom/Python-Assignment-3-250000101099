# Write a program to reverse a string without using built-in reverse functions.

text = input("Enter a string: ")
reversed_text = ""

for ch in text:
    reversed_text = ch + reversed_text

print("Reversed string:", reversed_text)
