# 2. BUILT-IN FUNCTIONS
# ---------------------
numbers = [
    45, 12, 78, 23, 90, 12, 5, 67, 34, 89,
    0, -15, 56, 23, 100, 8, 45, 72, -30, 19,
    63, 91, 4, 38, 56, 11, 84, 27, 0, 99,
    16, 73, -8, 42, 65, 31, 87, 14, 50, 22,
    96, 3, 68, 35, 81, 17, 54, 29, 76, 10,
    43, 88, 6, 59, 25, 93, 37, 70, 13, 48,
    82, 21, 64, 9, 97, 32, 55, 18, 75, 41,
    86, 2, 61, 28, 94, 39, 69, 15, 52, 24,
    79, 7, 46, 33, 98, 20, 57, 30, 83, 44,
    66, 1, 92, 26, 60, 36, 85, 40, 74, 47
]
# 1. len()          - Find the number of elements
print(f"Length of numbers list: {len(numbers)}\n")

# 2. max()          - Find the largest element
maximum = max(numbers)
print(f"Max number in list => index:{numbers.index(maximum)} max:{maximum}\n")

# 3. min()          - Find the smallest element
minimum = min(numbers)
print(f"Min number in list => index:{numbers.index(minimum)} min:{minimum}\n")

# 4. sum()          - Calculate the sum of elements
print(f"Sum of numbers list: {sum(numbers)}\n")
# 5. sorted()       - Return a new sorted list
print(f"Sorted numbers list: {sorted(numbers)}\n")

# 6. any()          - Check if at least one element is True
print(f"List contain numbers <0: {any(number < 0 for number in numbers)}\n")
# 7. all()          - Check if all elements are True
print(f"All numbers are even: {all(number % 2 == 0 for number in numbers)}\n")

# 8. enumerate()    - Iterate with index and element
print(f"Numbers less than 0 (use enumerate to iterate): ")
for i,number in enumerate(numbers):
    if number < 0:
        print(f"{i}: {number}")
# 9. reversed()     - Iterate through elements in reverse order
print(f"Numbers less than 0 (use reversed to iterate): ")
for i,number in enumerate(reversed(numbers)):
    if number < 0:
        print(f"{i}: {number}")