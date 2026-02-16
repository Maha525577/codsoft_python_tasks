def smart_calculator():

    print("\nWelcome to SmartCalc")
    print("Type 'exit' anytime to close the calculator.\n")

    while True:
        first_input = input("Enter first number: ")

        if first_input.lower() == "exit":
            print("Closing SmartCalc. Goodbye!")
            break

        second_input = input("Enter second number: ")
        if second_input.lower() == "exit":
            print("Closing SmartCalc. Goodbye!")
            break

        operator = input("Choose operator (+, -, *, /, %): ")

        try:
            num1 = float(first_input)
            num2 = float(second_input)
        except ValueError:
            print("Please enter valid numeric values.\n")
            continue

        if operator == "+":
            answer = num1 + num2
        elif operator == "-":
            answer = num1 - num2
        elif operator == "*":
            answer = num1 * num2
        elif operator == "/":
            if num2 == 0:
                print("Division by zero is not allowed.\n")
                continue
            answer = num1 / num2
        elif operator == "%":
            answer = num1 % num2
        else:
            print("Invalid operator selected.\n")
            continue

        print(f"Result: {num1} {operator} {num2} = {answer}\n")


smart_calculator()