"""
=========================Project========================
Project: Build a Quiz Game

Multiple choice questions
Score tracking
Difficulty levels
"""

questions = (
    "Q1. Which keyword is used to define a function in Python?",
    "Q2. What does the break statement do?",
    "Q3. Which loop is best when the number of iterations is unknown?",
    "Q4. What does return do in a function?",
    "Q5. Which statement is TRUE about functions?",
)

options = (
    ("A) func", "B) define", "C) def", "D) function"),
    (
        "A) Stops the current iteration",
        "B) Skips one loop cycle",
        "C) Exits the loop completely",
        "D) Pauses the loop",
    ),
    ("A) for loop", "B) while loop", "C) do-while loop", "D) foreach loop"),
    (
        "A) Prints a value",
        "B) Ends program execution",
        "C) Sends a value back to the caller",
        "D) Stops a loop",
    ),
    (
        "A) Functions can not return values",
        "B) Functions must always take input",
        "C) Functions help avoid code repetition",
        "D) Functions can only be used once",
    ),
)

answers = ("c", "c", "b", "c", "c")

"""===============Logic of quiz game starts here===================="""

print("=" * 30, "Quiz Game", "=" * 30)
score = 0
question_num = 0
valid_input = ("a", "b", "c", "d")

for question in questions:
    print(question)

    for option in options[question_num]:
        print(option)

    guess = input("enter a, b, c, d: ").lower()
    if not guess.lower()  in valid_input:
        print("Valid outputs are a, b, c, d")
        break

    if guess == answers[question_num]:
        print("Correct answer", score, sep="\n")
        score += 1
    else:
        print("Wrong answer", f"correct answer is {answers[question_num]}", sep="\n")
        
    question_num += 1
    print(question_num)


print(f"Your score {score} out of 5")