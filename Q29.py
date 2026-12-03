# Write a program to check whether a number is divisible by 5 and 11.
number = int(input("Enter a number: "))
if number % 5 == 0 and number % 11 == 0:
    print("Divisible by 5 and 11")
else:
    print("Not divisible by 5 and 11")
