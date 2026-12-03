# Write a program to join a list of words into a single string using the join() method.

words = input("Enter words separated by spaces: ").split()
sentence = " ".join(words)
print("Joined string:", sentence)
