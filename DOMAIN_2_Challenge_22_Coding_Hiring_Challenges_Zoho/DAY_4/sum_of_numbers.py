n = int(input("How many numbers? "))
total = 0
for index in range(1, n + 1):
    value = float(input(f"Enter number {index}: "))
    total += value
print("Sum:", total)
