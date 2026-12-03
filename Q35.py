# Write a program to sort a list in ascending and descending order.

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

print("Ascending order:", sorted(numbers))
print("Descending order:", sorted(numbers, reverse=True))
