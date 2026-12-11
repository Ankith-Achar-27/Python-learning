# Write a function to check whether a number is even or odd.

def check_even_odd(num):
    return num % 2 == 0



number = int(input("Enter a number: "))

if check_even_odd(number):
    print(f"{number} is Even")
else:
    print(f"{number} is Odd")