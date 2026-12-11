numbers = (10, 20, 10, 30, 20, 40, 30, 50)
unique_numbers = []

seen = set()
j = 0
while j < len(numbers):
    if numbers[j] not in seen:
        unique_numbers.append(numbers[j])
        seen.add(numbers[j])

    j += 1

print(unique_numbers)