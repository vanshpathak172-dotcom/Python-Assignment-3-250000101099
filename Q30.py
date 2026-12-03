# Write a program to count the number of even and odd elements in a list.

numbers = list(map(int, input("Enter integers separated by spaces: ").split()))
even_count = sum(1 for n in numbers if n % 2 == 0)
odd_count = sum(1 for n in numbers if n % 2 != 0)

print("Even elements:", even_count)
print("Odd elements:", odd_count)
