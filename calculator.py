print("calculator")
while True:
    num1 = int(input("Enter number 1: "))
    oper = input("Enter operator (+, -, *, /, //, %, **): ")
    num2 = int(input("Enter number 2: "))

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

    dec = input("Do you want to continue? Yes[Y] No[N]")
    if dec == "Y":
        continue
    elif dec == "N":
        break