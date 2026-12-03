# Write a program to find the greatest among two numbers.
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
if a > b:
    print("Greatest:", a)
elif b > a:
    print("Greatest:", b)
else:
    print("Both numbers are equal.")
