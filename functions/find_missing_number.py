# Write a function find_missing(numbers).
# You are given a list containing numbers from 1 to n, but one number is missing.

def find_missing(numbers):
    n = len(numbers)+1
    natural_sum = n * (n+1) // 2
    add = 0
    for num in numbers:
        add += num

    return int(natural_sum - add)

test_cases = [
    [1, 2, 3, 5, 6],
    [1, 3, 4, 5],
    [2, 3, 4, 5, 6],
    [1, 2, 3, 4],
    [1, 2, 4, 5, 6, 7],
    [1, 2, 3, 4, 5, 7, 8, 9],
    [2],
    [2, 3],
    [1, 3]
]

for numbers in test_cases:
    print(f"{numbers} -> {find_missing(numbers)}")