# Write a function sum_of_digits(num) that returns the sum of all digits in a number.

def sum_of_digits(num):
    num = abs(num)
    add = 0
    while num>0:
        add += num%10
        num //= 10
    return add

num = int(input("Enter a number: "))
print(f"Sum of digits of {num} : {sum_of_digits(num)}")