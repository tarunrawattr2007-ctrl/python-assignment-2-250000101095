# Write a program to check whether a number is even or odd using a bitwise operator.
number = int(input("Enter a number: "))
if number & 1:
    print("Odd")
else:
    print("Even")
