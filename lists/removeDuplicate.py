# 12. Remove duplicate elements from a list.

numbers = [10, 20, 30, 10, 40, 20, 50]

seen = set()
new_numbers = []

for num in numbers:
    if num not in seen:
        new_numbers.append(num)
        seen.add(num)

print(f"Unique numbers: {new_numbers}")