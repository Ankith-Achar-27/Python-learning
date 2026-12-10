
# ==========================================
# 3. LIST OPERATIONS
# ==========================================


# 1. INDEXING

numbers = [10, 20, 30, 40, 50]

print("1. INDEXING")
print(numbers[0])  # First element: 10
print(numbers[2])  # Third element: 30
print(numbers[4])  # Last element: 50


# 2. NEGATIVE INDEXING
# Access elements from the end of the list.
# -1 = Last element, -2 = Second last, etc.

print("\n2. NEGATIVE INDEXING")
print(numbers[-1])  # 50
print(numbers[-2])  # 40
print(numbers[-3])  # 30


# 3. SLICING
# Syntax: list[start:stop:step]
# Stop index is excluded.

print("\n3. SLICING")
print(numbers[1:4])   # [20, 30, 40]
print(numbers[:3])    # [10, 20, 30]
print(numbers[2:])    # [30, 40, 50]
print(numbers[::2])   # [10, 30, 50]
print(numbers[::-1])  # [50, 40, 30, 20, 10]


# 4. UPDATING LIST ELEMENTS
# Lists are mutable, so elements can be modified.

print("\n4. UPDATING LIST ELEMENTS")

numbers[1] = 100
print(numbers)  # [10, 100, 30, 40, 50]

# Update multiple elements using slicing.
numbers[1:3] = [200, 300]
print(numbers)  # [10, 200, 300, 40, 50]


# 5. LIST CONCATENATION (+)
# Combines two lists into a new list.

print("\n5. LIST CONCATENATION")

list1 = [10, 20, 30]
list2 = [40, 50, 60]

result = list1 + list2
print(result)  # [10, 20, 30, 40, 50, 60]


# 6. LIST REPETITION (*)
# Repeats the elements of a list.

print("\n6. LIST REPETITION")

numbers = [1, 2, 3]

result = numbers * 3
print(result)  # [1, 2, 3, 1, 2, 3, 1, 2, 3]

zeros = [0] * 5
print(zeros)  # [0, 0, 0, 0, 0]


# 7. MEMBERSHIP OPERATORS (in, not in)
# Checks whether an element exists in a list.

print("\n7. MEMBERSHIP OPERATORS")

numbers = [10, 20, 30, 40, 50]

print(30 in numbers)       # True
print(100 in numbers)      # False
print(100 not in numbers) # True
print(20 not in numbers)  # False

if 30 in numbers:
    print("30 exists in the list")


# 8. LIST UNPACKING
# Assigns list elements to individual variables.

print("\n8. LIST UNPACKING")

numbers = [10, 20, 30]

a, b, c = numbers

print(a)  # 10
print(b)  # 20
print(c)  # 30

# Using * to collect multiple elements into a list.

numbers = [10, 20, 30, 40, 50]

first, *middle, last = numbers

print(first)   # 10
print(middle)  # [20, 30, 40]
print(last)    # 50


# 9. NESTED LISTS
# A list containing other lists.

print("\n9. NESTED LISTS")

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0])     # [1, 2, 3]
print(matrix[1][0])  # 4
print(matrix[2][2])  # 9

# Iterating through a nested list.

for row in matrix:
    for num in row:
        print(num, end=" ")
    print()


# 10. LIST COMPREHENSION
# Shorter way to create lists using expressions and conditions.

print("\n10. LIST COMPREHENSION")

numbers = [1, 2, 3, 4, 5]

# Create a list of squares.
squares = [num ** 2 for num in numbers]
print(squares)  # [1, 4, 9, 16, 25]

# Extract even numbers.
even = [num for num in numbers if num % 2 == 0]
print(even)  # [2, 4]

# Extract odd numbers.
odd = [num for num in numbers if num % 2 != 0]
print(odd)  # [1, 3, 5]

# Using if-else to transform every element.
result = ["Even" if num % 2 == 0 else "Odd" for num in numbers]
print(result)  # ['Odd', 'Even', 'Odd', 'Even', 'Odd']


# 11. ZIP() WITH LISTS
# Combines corresponding elements from multiple iterables.
# Returns an iterator of tuples.

print("\n11. ZIP() WITH LISTS")

names = ["Ankith", "Rahul", "Kiran"]
marks = [90, 85, 95]

result = list(zip(names, marks))
print(result)
# [('Ankith', 90), ('Rahul', 85), ('Kiran', 95)]

# Iterating through zipped lists.

for name, mark in zip(names, marks):
    print(f"{name}: {mark}")

# Creating a dictionary using zip().
student_marks = dict(zip(names, marks))
print(student_marks)
# {'Ankith': 90, 'Rahul': 85, 'Kiran': 95}

# zip() stops at the shortest iterable by default.

a = [10, 20, 30]
b = [1, 2]

print(list(zip(a, b)))
# [(10, 1), (20, 2)]
