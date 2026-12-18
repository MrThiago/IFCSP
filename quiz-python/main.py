import subprocess
import sys
import helper_functions as hf


print("""
Welcome to the Python Maths Quiz!

Before you start, you can customise your quiz:

- Number of questions: Choose between 3 and 50.
- Quiz mode: Choose between Command Line or an interactive webpage (UI).
- Difficulty levels: Questions are divided into Easy, Medium and Hard.

Follow the instructions below, have fun and good luck! 🚀
""")

print("----------------------------")
print("Let's get started!")
print("----------------------------")

# Get the number of questions from the user
num_questions = hf.get_number_of_questions()

print(f"You have chosen to answer {num_questions} questions. "
      "Now let's move on to selecting the quiz mode: \n")

print("1. Console Quiz")
print("2. Web Quiz (Streamlit)")
print("3. Exit")

choice = input("Enter your choice (1-3): ")
if choice == "1":
    print("You have chosen the Console Quiz.")
    subprocess.run([sys.executable, "console_quiz.py", str(num_questions)])
elif choice == "2":
    print("You have chosen the Streamlit Quiz.")
    subprocess.run(["streamlit", "run", "streamlit_quiz.py", str(num_questions)])
elif choice == "3":
    print("Exiting the quiz. Goodbye!")
    exit()
else:
    print("Invalid choice. Please restart the quiz and choose a valid option.")