# Write a program to find the second-largest element in a list.

numbers = list(map(float, input("Enter numbers separated by spaces: ").split()))
unique_numbers = sorted(set(numbers), reverse=True)

if len(unique_numbers) >= 2:
    print("Second-largest element:", unique_numbers[1])
else:
    print("At least two distinct numbers are required.")
