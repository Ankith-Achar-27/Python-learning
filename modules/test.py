from packages.maths import addition,subtraction
from packages.subpackage.mult import mult

num1 = 5
num2 = 2

print(f"Addition {num1} and {num2}: {addition(num1, num2)}")
print(f"Subtraction {num1} and {num2}: {subtraction(num1, num2)}")
print(f"Multiplication {num1} and {num2}: {mult(num1, num2)}")