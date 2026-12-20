def sum():
    num1 = int(input("enter first number"))
    num2 = int(input("enter second number"))
    result = num1 + num2
    print(num1, "+", num2, "=", result)
    return result

def sub():
    num1 = int(input("enter first number"))
    num2 = int(input("enter second number"))
    result = num1 - num2
    print(num1, "-", num2, "=", result)
    return result

def mult():
    num1 = int(input("enter first number"))
    num2 = int(input("enter second number"))
    result = num1 * num2
    print(num1, "*", num2, "=", result)
    return result

def div():
    num1 = int(input("enter first number"))
    num2 = int(input("enter second number"))
    if num2 == 0:
        print("division by zero")
        return
    result = num1 / num2
    print(num1, "/", num2, "=", result)
    return result

while True:
    print("===========Calac===========")
    print("1.Sum")
    print("2.Sub")
    print("3.Mult")
    print("4.Div")
    print("5.Exit")
    choice = int(input("enter your choice"))
    if choice == 1:
        sum()
    elif choice == 2:
        sub()
    elif choice == 3:
        mult()
    elif choice == 4:
        div()
    else:
        break