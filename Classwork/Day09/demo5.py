# elif condition

# Finding max num from two numbers

num1 = int(input("Enter the first number "))
num2 = int(input("Enter the second number "))

max = 0

if num1 > num2:
    max = num1
    print(f"num1 is max = {max}")
elif num1 == num2:
    print("Both numbers are equal")
else:
    max = num2
    print(f"num2 is max = {max}")