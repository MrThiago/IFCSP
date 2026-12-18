def get_number_of_questions():
    while True:
        try:
            num_questions = int(input("Enter the number of questions (3-50): "))
            if 3 <= num_questions <= 50:
                break
            else:
                print("Please enter a number between 3 and 50.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    return num_questions


def split_into_three(count):
    base = count // 3
    remainder = count % 3
    return [base + remainder, base, base]


def getValidUserAnswer(question):
    while True:
        user_answer = input(f"{question} = ")
        try:
            return int(user_answer)
        except ValueError:
            print("Invalid input. Please enter a valid number.")