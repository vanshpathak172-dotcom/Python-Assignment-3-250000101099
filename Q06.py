# Write a program to count uppercase and lowercase characters in a string.

text = input("Enter a string: ")
uppercase_count = 0
lowercase_count = 0

for ch in text:
    if ch.isupper():
        uppercase_count += 1
    elif ch.islower():
        lowercase_count += 1

print("Uppercase characters:", uppercase_count)
print("Lowercase characters:", lowercase_count)
