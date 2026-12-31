print("calculator")
while True:
    try:
        num1 = float(input("Enter number 1: "))
        oper = input("Enter operator (+, -, *, /, //, %, **): ")
        num2 = float(input("Enter number 2: "))
    except ValueError:
        print("Unknown symbol! Please try entering a number.")
        continue
    try:
        if oper == "+":
            result = num1 + num2
        elif oper == "-":
            result = num1 - num2
        elif oper == "*":
            result = num1 * num2
        elif oper == "/":
            result = num1 / num2
        elif oper == "//":
            result = num1 // num2
        elif oper == "%":
            result = num1 % num2
        elif oper == "**":
            result = num1 ** num2
        else:
            print("Unknown operator!")
        if oper in ["+", "-", "*", "/", "//", "%", "**"]:
            print(result)

    except ZeroDivisionError:
        print("Division by 0 is impossible")

    while True:
        dec = input("Do you want to continue? Yes[Y, y] No[N, n]").lower()

        if dec == "y":
            break
        elif dec == "n":
            break
        else:
            print("Unknown command!")

    if dec == "n":
        break