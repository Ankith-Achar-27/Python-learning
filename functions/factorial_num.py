def factorial(num):
    if num <= 1:
        return 1
    else:
        return num * factorial(num-1)

num = int(input("Enter a number: "))
if num < 0:
    print("Sorry, entered a negative number.Give positive number.")
else:
    print(f"{num}! = {factorial(num)}")