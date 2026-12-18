from questions import generate_question
import helper_functions as hf
import sys

# Console-based quiz game

# Generate the quiz questions
num_questions = int(sys.argv[1])
questions = generate_question(num_questions)
score = 0

print(f"\nLet's get started! There are {len(questions)} questions. \n")

for i, (question, answer) in enumerate(questions, start=1):
    user_answer = hf.getValidUserAnswer(question) 
    
    if user_answer == answer:
        print("Correct!")
        score += 1
    else:
        print(f"Incorrect. The correct answer is {answer}.\n")

# Final results
percentage = (score / len(questions)) * 100

print("\n--------- FINAL RESULTS ---------")
print(f"Your score: {score}/{len(questions)}")
print(f"Percentage: {percentage:.1f}%\n")

if score == len(questions):
    print("Excellent! Full marks!")
elif score >= len(questions) // 2:
    print("Well done! You passed the quiz.")
else:
    print("Better luck next time.")

print("Thanks for playing!\n")