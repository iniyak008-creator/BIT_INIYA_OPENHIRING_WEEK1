print("CHALLENGE 32 — DAY 1 BASELINE ASSESSMENT")
name = input("Enter your name: ")
age_text = input("Enter your age: ")
try:
    age = int(age_text)
    print("Student details")
    print("Name:", name)
    print("Age:", age)
except ValueError:
    print("Please enter age as a whole number.")

print("Python and logic baseline")
a, b = 12, 5
print("a + b =", a + b)
print("a > b:", a > b)
if a > b:
    print("Logic check: a is greater than b")
else:
    print("Logic check: a is not greater than b")
