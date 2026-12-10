# 10. Reverse a list without using reverse().
numbers = [
    45, 12, 78, 23, 90, 12, 5, 67, 34, 89,
    0, -15, 56, 23, 100, 8, 45, 72, -30, 19,
    63, 91, 4, 38, 56, 11, 84, 27, 0, 99
]
reversed_numbers = []
for i in range(len(numbers)-1,-1,-1):
    reversed_numbers.append(numbers[i])

print(f"Reversed List: {reversed_numbers}")

# use slicing

new_list = numbers[::-1]
print(f"Reversed List: {new_list}")