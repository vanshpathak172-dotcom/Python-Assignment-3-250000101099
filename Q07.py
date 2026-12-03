# Write a program to count the number of digits, alphabets and special characters in a string.

text = input("Enter a string: ")
digit_count = 0
alphabet_count = 0
special_count = 0

for ch in text:
    if ch.isdigit():
        digit_count += 1
    elif ch.isalpha():
        alphabet_count += 1
    else:
        special_count += 1

print("Digits:", digit_count)
print("Alphabets:", alphabet_count)
print("Special characters:", special_count)
