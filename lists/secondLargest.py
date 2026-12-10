# 13. Find the second-largest unique element.

numbers = [10, 20, 30, 10, 40, 20, 50]

unique_numbers = list(set(numbers))
unique_numbers.sort()

if len(unique_numbers) > 1:
    print(f"Second largest number: {unique_numbers[-2]}")
else:
    print("Second largest number doesn't exist")