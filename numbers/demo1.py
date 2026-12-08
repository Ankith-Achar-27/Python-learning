from math import sqrt, pow, ceil, floor, factorial, log

num = 16
print(sqrt(num)) #4.0
print(pow(num, 2)) #256.0
print(ceil(4.2)) #5
print(floor(4.8)) #4
print(factorial(5)) #120
print(log(100, 10)) #2.0

print(round(4.5)) #4
#print(num + " is a number") #TypeError: unsupported operand type(s) for +: 'int' and 'str'
print(str(num) + " is a number") #16 is a number
print("The square root of " + str(num) + " is " + str(sqrt(num))) #The square root of 16 is 4.0
