# 11. Create a copy of a list and modify the copy.
numbers = [10, 20, 30, 40, 50]

copied_numbers = numbers.copy()

copied_numbers.append(60)
copied_numbers[0] = 100

print(f"Original: {numbers}")
print(f"Copy: {copied_numbers}")