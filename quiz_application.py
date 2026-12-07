
questions = [
    {
        "question": "Which language is used for AI development?",
        "options": ["A. HTML", "B. Python", "C. CSS", "D. SQL"],
        "answer": "B"
    },
    {
        "question": "Who developed Python?",
        "options": ["A. James Gosling", "B. Dennis Ritchie",
                    "C. Guido van Rossum", "D. Charles Babbage"],
        "answer": "C"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["A. Integer", "B. String",
                    "C. Float", "D. Boolean"],
        "answer": "D"
    },
    {
        "question": "Which function displays output in Python?",
        "options": ["A. input()", "B. print()",
                    "C. display()", "D. show()"],
        "answer": "B"
    },
    {
        "question": "Which symbol is used for comments?",
        "options": ["A. //", "B. /* */",
                    "C. #", "D. @@"],
        "answer": "C"
    }
]

score = 0

print("===== PYTHON QUIZ APPLICATION =====")

name = input("Enter your name: ")

print("\nWelcome", name)
print("Choose the correct answer.\n")

for q in questions:
    print(q["question"])

    for option in q["options"]:
        print(option)

    answer = input("Enter option (A/B/C/D): ").upper()

    if answer == q["answer"]:
        print("Correct Answer!\n")
        score += 1
    else:
        print("Wrong Answer!")
        print("Correct answer:", q["answer"], "\n")

total = len(questions)

print("===== QUIZ RESULT =====")
print("Name:", name)
print("Total Questions:", total)
print("Correct Answers:", score)
print("Wrong Answers:", total - score)
print("Final Score:", score, "/", total)

percentage = (score / total) * 100

print("Percentage:", percentage, "%")

if percentage >= 80:
    print("Excellent Performance!")
elif percentage >= 60:
    print("Good Performance!")
elif percentage >= 40:
    print("Average Performance!")
else:
    print("Keep Practicing!")

print("Thank you for participating!")
