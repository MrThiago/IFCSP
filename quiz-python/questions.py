import random
import helper_functions as hf

def generate_question(num_questions):
    split = hf.split_into_three(num_questions)
    easy = split[0]
    medium = split[1]
    hard = split[2]

    questions = []

    # 5 Easy questions
    for i in range(easy):
        a = random.randint(10, 20)
        b = random.randint(20, 30)
        questions.append((f"{a} + {b}", a + b))

    # 5 Medium questions
    for i in range(medium):
        a = random.randint(2, 11)
        b = random.randint(2, 11)
        questions.append((f"{a} x {b}", a * b))

    # 5 Hard questions
    for i in range(hard):
        a = random.randint(8, 50)
        b = random.randint(1, 50)
        questions.append((f"{a} x {b}", a * b))

    return questions