from art import logo

print(logo)


def add(n1, n2):
    return n1 + n2


def subtract(n1, n2):
    return n1 - n2


def multiply(n1, n2):
    return n1 * n2


def divide(n1, n2):
    return n1 / n2


operations = {"+": add, "-": subtract, "*": multiply, "/": divide}

# print(operations["*"](4, 8))
previous_result = 0

# continue_with_previous_result = False

while True:
    # if not continue_with_previous_result:
    user_input_1 = float(input("What is the first number?: "))
    for key in operations:
        print(key)
    user_input_operation = input("Pick an operation: ")
    user_input_2 = float(input("What is the next number?: "))
    previous_result = operations[user_input_operation](user_input_1, user_input_2)
    print(f"{user_input_1} {user_input_operation} {user_input_2} = {previous_result}")
    user_input_continue_with_previous_result = input(
        f"Type 'y' to continue calculating with {previous_result}, or type 'n' to start a new calculation: "
    )
    if user_input_continue_with_previous_result == "n":
        continue
    while user_input_continue_with_previous_result == "y":
        for key in operations:
            print(key)
        user_input_operation = input("Pick an operation: ")
        user_input_2 = float(input("What is the next number?: "))
        new_previous_result = operations[user_input_operation](
            previous_result, user_input_2
        )
        print(
            f"{previous_result} {user_input_operation} {user_input_2} = {new_previous_result}"
        )
        previous_result = new_previous_result
        user_input_continue_with_previous_result = input(
            f"Type 'y' to continue calculating with {previous_result}, or type 'n' to start a new calculation: "
        )
        if user_input_continue_with_previous_result == "n":
            previous_result = 0
            break
        else:
            continue
