# Simple Quiz Application

score = 0

questions = [
    {
        "question": "Python किसने बनाया?",
        "answer": "guido"
    },
    {
        "question": "भारत की राजधानी क्या है?",
        "answer": "delhi"
    },
    {
        "question": "2 + 2 = ?",
        "answer": "4"
    }
]

for q in questions:
    user_answer = input(q["question"] + " : ").lower()

    if user_answer == q["answer"]:
        print("Correct Answer!")
        score += 1
    else:
        print("Wrong Answer!")

print("\nQuiz Finished")
print("Your Score:", score, "/", len(questions))
