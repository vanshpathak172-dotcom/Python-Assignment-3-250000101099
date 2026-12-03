# Write a program to demonstrate list slicing with different index ranges.

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

print("Complete list:", numbers)
print("First three elements:", numbers[:3])
print("From index 2 onward:", numbers[2:])
print("Index 1 to 4:", numbers[1:5])
print("Every second element:", numbers[::2])
print("List in reverse order:", numbers[::-1])
