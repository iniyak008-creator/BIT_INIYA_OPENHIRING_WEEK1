"""Optional self-check for the Day 1 computing and digital-safety baseline."""

questions = [
    ("Which component executes program instructions?", ["CPU", "Monitor", "Keyboard"], 1),
    ("Which memory is usually temporary/volatile?", ["SSD", "RAM", "DVD"], 2),
    ("What should you do with an unexpected login link?", ["Open it", "Share it", "Verify it without opening the link"], 3),
    ("What does an operating system do?", ["Manages computer resources", "Prints paper only", "Creates electricity"], 1),
    ("What is a safer account practice?", ["Share OTPs", "Use unique passwords and MFA", "Reuse one password everywhere"], 2),
]

score = 0
print("HACKSPLOSION 2026 - DAY 1 BASELINE SELF-CHECK")
print("Answer by entering 1, 2, or 3.")

for number, (question, options, correct) in enumerate(questions, start=1):
    print(f"{number}. {question}")
    for option_number, option in enumerate(options, start=1):
        print(f"   {option_number}. {option}")
    while True:
        try:
            answer = int(input("Your answer: "))
            if answer in (1, 2, 3):
                break
            print("Please enter 1, 2, or 3.")
        except ValueError:
            print("Please enter a number: 1, 2, or 3.")
    if answer == correct:
        print("Correct!\n")
        score += 1
    else:
        print(f"Review this topic. Correct option: {correct}.\n")

print(f"Baseline score: {score}/{len(questions)}")
print("Use this result as a starting point, then record what you learned in your notes.")
