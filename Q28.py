# Write a program to find the largest and smallest elements in a list.

numbers = list(map(float, input("Enter numbers separated by spaces: ").split()))

if numbers:
    print("Largest element:", max(numbers))
    print("Smallest element:", min(numbers))
else:
    print("The list is empty.")
