n = int(input("Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer.")
else:
    total = 0
    for value in range(1, n + 1):
        total += value
    print("Sum:", total)
