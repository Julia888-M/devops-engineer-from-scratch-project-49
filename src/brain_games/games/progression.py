import random

RULES = "What number is missing in the progression?"


def generate_progression(start, step, length):
    return [str(start + index * step) for index in range(length)]


def get_question_and_answer():
    start = random.randint(1, 50)
    step = random.randint(1, 10)
    length = random.randint(5, 10)

    progression = generate_progression(start, step, length)
    hidden_index = random.randint(0, length - 1)

    correct_answer = progression[hidden_index]
    progression[hidden_index] = ".."
    question = " ".join(progression)

    return question, correct_answer


