print("\n\n******************************************\n")
print("Welcome to the Basic Calculator!")
print("\n******************************************\n\n")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\nEnter your choice of operation(1-5):")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")
print("5. Modulus (%)")

choice = int(input("\nEnter your choice (1-5): "))

match choice:
    case 1:
        result = num1 + num2
        print(f"\nThe result of addition is: {result}")
    case 2:
        result = num1 - num2
        print(f"\nThe result of subtraction is: {result}")
    case 3:
        result = num1 * num2
        print(f"\nThe result of multiplication is: {result}")
    case 4:
        if num2 != 0:
            result = num1 / num2
            print(f"\nThe result of division is: {result}")
        else:
            print("\nError: Division by zero is not allowed.")
    case 5:
        if num2 != 0:
            result = num1 % num2
            print(f"\nThe result of modulus is: {result}")
        else:
            print("\nError: Division by zero is not allowed.")
    case _:
        print("\nInvalid choice. Please select a valid operation (1-5).")
