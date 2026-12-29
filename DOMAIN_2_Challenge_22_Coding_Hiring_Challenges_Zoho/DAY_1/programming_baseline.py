print("CHALLENGE 22 — DAY 1 PROGRAMMING BASELINE")
first = int(input("Enter first integer: "))
second = int(input("Enter second integer: "))
print("Addition:", first + second)
print("Subtraction:", first - second)
print("Multiplication:", first * second)
if first > second:
    print("First number is greater")
elif second > first:
    print("Second number is greater")
else:
    print("Both numbers are equal")
