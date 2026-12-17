"""Simple command-line calculator.

Run it, type two numbers and an operator (+ - * /), get the result.
Type 'q' to quit.
"""


def calculate(a, b, operator):
    if operator == "+":
        return a + b
    if operator == "-":
        return a - b
    if operator == "*":
        return a * b
    if operator == "/":
        return a / b if b != 0 else "Error: cannot divide by zero"
    return "Unknown operator"


if __name__ == "__main__":
    while True:
        first = input("First number (or q to quit): ")
        if first.lower() == "q":
            break
        operator = input("Operator (+ - * /): ")
        second = input("Second number: ")
        print("Result:", calculate(float(first), float(second), operator))
