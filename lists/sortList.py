# 7. Sort a list in ascending and descending order.

numbers = [
    45, 12, 78, 23, 90, 12, 5, 67, 34, 89,
    0, -15, 56, 23, 100, 8, 45, 72, -30, 19,
    63, 91, 4, 38, 56, 11, 84, 27, 0, 99
]
numbers.sort()
print(f"Sorted list(Ascending): {numbers})")
numbers.sort(reverse=True)
print(f"Sorted list(Descending): {numbers})")