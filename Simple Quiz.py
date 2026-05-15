#Simple Quiz

questions = {
    "What is the capital of Pakistan?": "islamabad",
    "Which language is used for AI?": "python",
    "What does CPU stand for?": "central processing unit"
}

score = 0

print("----- Simple Quiz System -----")

for question, correct_answer in questions.items():
    print("\n" + question)
    user_answer = input("Your answer: ").lower()

    if user_answer == correct_answer:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")

print("\n--- Quiz Result ---")
print("Total Questions:", len(questions))
print("Correct Answers:", score)
print("Wrong Answers:", len(questions) - score)

percentage = (score / len(questions)) * 100
print("Percentage:", percentage, "%")

if percentage >= 70:
    print("Result: Pass")
else:
    print("Result: Fail")