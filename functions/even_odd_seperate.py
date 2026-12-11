# Write a function separate_even_odd(numbers) that returns two lists:
# - One containing all even numbers.
# - One containing all odd numbers.

def separate_even_odd(numbers):
    even = []
    odd = []
    for number in numbers:
        if number % 2 == 0:
            even.append(number)
        else:
            odd.append(number)

    return even, odd

test_cases = [
    [10, 15, 20, 25, 30, 35],
    [1, 2, 3, 4, 5],
    [2, 4, 6, 8],
    [1, 3, 5, 7],
    [0, 1, 2, 3],
    [-1, -2, -3, -4],
    [],
    [0]
]

for numbers in test_cases:
    even, odd = separate_even_odd(numbers)
    print(f"Input: {numbers}")
    print(f"Even: {even}")
    print(f"Odd: {odd}")
    print("-" * 30)