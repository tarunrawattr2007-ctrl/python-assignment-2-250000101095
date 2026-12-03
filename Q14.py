# Write a program to check whether a number is divisible by both 3 and 5 using logical operators.
number = int(input("Enter a number: "))
if number % 3 == 0 and number % 5 == 0:
    print("Divisible by both 3 and 5.")
else:
    print("Not divisible by both 3 and 5.")
