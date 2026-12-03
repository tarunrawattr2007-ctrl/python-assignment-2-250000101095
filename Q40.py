# Write a program to print all prime numbers within a given range.
start = int(input("Enter start: "))
end = int(input("Enter end: "))
for number in range(start, end + 1):
    if number > 1:
        for i in range(2, int(number ** 0.5) + 1):
            if number % i == 0:
                break
        else:
            print(number)
