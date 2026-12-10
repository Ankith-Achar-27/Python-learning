# 18. Separate even and odd numbers.

numbers = [12, 7, 24, 9, 16, 3, 21, 8, 14, 5, 18, 11]
even = []
odd = []

for num in numbers:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print(f"Original list: {numbers}")
print(f"Even list: {even}")
print(f"Odd list: {odd}")