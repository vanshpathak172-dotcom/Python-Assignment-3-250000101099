# Write a program to calculate the sum and average of all elements in a list.

numbers = list(map(float, input("Enter numbers separated by spaces: ").split()))

if numbers:
    total = sum(numbers)
    average = total / len(numbers)
    print("Sum:", total)
    print("Average:", average)
else:
    print("The list is empty.")
