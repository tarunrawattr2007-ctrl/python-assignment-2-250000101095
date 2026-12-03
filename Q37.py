# Write a program to count the number of digits in a given integer.
number = abs(int(input("Enter an integer: ")))
count = 1 if number == 0 else 0
while number > 0:
    count += 1
    number //= 10
print("Number of digits:", count)
