# Write a function find_largest(a, b) that returns the largest of two numbers. Try it using return

def largest_number(num1, num2):
    if num1 > num2:
        return num1
    else:
        return num2

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = largest_number(num1, num2)

if num1 == num2:
    print(f"Both {num1} and {num2} are equal")

else:
    print(f"Among {num1} and {num2} : {result} is the largest")
