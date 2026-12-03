# Write a program to reverse a given integer using a while loop.
number = int(input("Enter an integer: "))
n = abs(number)
reverse = 0
while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n //= 10
if number < 0:
    reverse = -reverse
print("Reversed number:", reverse)
