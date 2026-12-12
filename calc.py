from calculator import add, subtract, multiply, divide

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", add(a, b))
print("Subtraction:", subtract(a, b))
print("Multiplication:", multiply(a, b))
print("Division:", divide(a, b))

def modulus(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a % b