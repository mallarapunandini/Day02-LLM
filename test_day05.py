from studybuddy.chains import make_flashcards, make_quiz
topic = "Python Programming"
# Generate quiz
print("\n===== STUDYBUDDY QUIZ =====")

quiz = make_quiz(topic)

score = 0

for i, question in enumerate(quiz.questions, start=1):

    print(f"\nQuestion {i}: {question.question}")

    for index, option in enumerate(question.options):
        print(f"{index}: {option}")

    user_input = input("Enter your answer (0-3): ")

    if user_input not in ["0", "1", "2", "3"]:
        print("Invalid input! Please enter 0, 1, 2, or 3.")
        continue

    answer = int(user_input)

    if answer == question.correct_index:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")
        print("Correct answer:", question.options[question.correct_index])

print("\n===== FINAL RESULT =====")
print(f"Your score: {score}/3")

