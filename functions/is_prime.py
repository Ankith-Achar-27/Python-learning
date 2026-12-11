# Write a function is_prime(num) that returns True if a number is prime and False otherwise.
# Examples:
# - 2 → True
# - 7 → True
# - 10 → False
# - 1 → False
# - 17 → True
import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

test_cases = [2, 3, 4, 7, 9, 17, 25, 29, 1, 0, -7, 100, 97, 121]

for num in test_cases:
    print(f"{num} -> {is_prime(num)}")
