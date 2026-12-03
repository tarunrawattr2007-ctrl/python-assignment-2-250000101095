# Write a program to calculate the sum of the first N natural numbers.
n = int(input("Enter N: "))
total = 0
for number in range(1, n + 1):
    total += number
print("Sum:", total)
