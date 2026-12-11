# Write a function remove_duplicates(numbers) that returns a new list containing only unique elements, preserving their original order.

def unique_list(num_list):
    unique = []
    for num in num_list:
        if num not in unique:
            unique.append(num)
    return unique

num_list = list(map(int, input("Give a number list(separated by space):").split()))
print(f"Unique numbers: {unique_list(num_list)}")