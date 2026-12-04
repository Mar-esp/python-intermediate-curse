number_1 = input(f"Enter first number: ")
number_2 = input(f"Enter second number: ")
operator = input(f"Choose an operator (+, -, *, /): ")


def add(number_1, number_2):
    return number_1 + number_2

def substract(number_1, number_2):
    return number_1 - number_2

def multiply(number_1, number_2):
    return number_1 * number_2

def divide(number_1, number_2):
    if operator == 0:
        raise ZeroDivisionError("Cannot divide by 0.")
    return number_1 / number_2

operations = {
    "-": add,
    "-": substract,
    "*", multiply,
    "/", divide,
    }

def read_number(prompt):
    while True:
        text= input(prompt)
        try:
            return float(text)
        except ValueError:
            print(f"{text} is not a valid number. Please try again.")

def main():
    while True:
        number_1 = read_number("Enter the first number: ")
        number_2 = read_number("Enter the second number: ")
        operation = input (f"select the operation ({''.join(operations)}): ")
        try:
            if operation not in operations:
                raise ValueError(f"{operation} is not a valid operation.")
            print(operations[operation](number_1, number_2))
        except(ValueError, ZeroDivisionError) as e:
            print(e)
        if input(
            "Do you want to do another calculation? (yes/no)?: "
        ).strip().lower() in ("no", "in"):
            break
if __name__ == "main"__:
    main()


