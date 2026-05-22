##lets create a simple calculator in python
import utils.session
def add(x, y):
    return x + y    
def subtract(x, y):
    return x - y
def multiply(x, y):
    return x * y
def divide(x, y):
    return x / y
print("Select operation.")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")
switch = input("Enter choice(1/2/3/4): ")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
if switch == '1':
    print(num1, "+", num2, "=", add(num1, num2))
elif switch == '2':
    print(num1, "-", num2, "=", subtract(num1, num2))
elif switch == '3':
    print(num1, "*", num2, "=", multiply(num1, num2))
elif switch == '4':
    print(num1, "/", num2, "=", divide(num1, num2))
else:
    print("Invalid input")