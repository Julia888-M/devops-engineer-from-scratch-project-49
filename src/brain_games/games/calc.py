import random

RULES = "What is the result of the expression?"
OPERATORS = ("+", "-", "*")


def calculate(num1, num2, operator):
    match operator:
        case "+":
            return num1 + num2
        case "-":
            return num1 - num2
        case "*":
            return num1 * num2
        case _:
            raise ValueError(f"Unknown operator: {operator}")


def get_question_and_answer():
    num1 = random.randint(1, 30)
    num2 = random.randint(1, 30)
    operator = random.choice(OPERATORS)

    question = f"{num1} {operator} {num2}"
    correct_answer = str(calculate(num1, num2, operator))
    return question, correct_answer

