
def calculate(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b

    print("Addition =", addition)
    print("Subtraction =", subtraction)
    print("Multiplication =", multiplication)

    if b != 0:
        division = a / b
        print("Division =", division)
    else:
        print("Division is not possible")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

calculate(num1, num2)
