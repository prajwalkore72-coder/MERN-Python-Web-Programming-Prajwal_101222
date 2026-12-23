# Importing
import maths

def function1():
    

    num1 = int(input("Enter num1 = "))
    num2 = int(input("Enter num2 = "))

    sum = maths.add(num1,num2)

    print(f"Addition = {sum}")

# function1()

def function2():

    num1 = int(input("Enter num1 = "))
    num2 = int(input("Enter num2 = "))

    sum = maths.add(num1,num2)

    print(f"Addition = {sum}")

# function2()

def function3():
    import maths as m

    num1 = int(input("Enter num1 = "))
    num2 = int(input("Enter num2 = "))

    sum = m.sub(num1,num2)

    print(f"Subtraction = {sum}")

# function3()

def function4():
    from maths import mul

    num1 = int(input("Enter num1 = "))
    num2 = int(input("Enter num2 = "))

    mul = mul(num1,num2)

    print(f"Multiplication = {mul}")

# function4()

def function5():
    from maths import div as d

    num1 = int(input("Enter num1 = "))
    num2 = int(input("Enter num2 = "))

    div = d(num1,num2)

    print(f"Division = {div}")

function5()