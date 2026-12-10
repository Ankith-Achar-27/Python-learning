
# ==========================================
# PYTHON LISTS - PRACTICE
# ==========================================


# 1. BASIC LIST METHODS
# ---------------------
# 1. append()       - Add a single element at the end
friends = ["Bhima","Gowtham","Suhas","Veekshith","Prathap"]
friends.append("Ankith")
print(friends)

# 2. extend()       - Add multiple elements to a list
my_friends = ["Bhima","Gowtham"]
my_friends.extend(["Appu","Suhas"])
print(my_friends)

# 3. insert()       - Insert an element at a specific index
my_friends.insert(1,"Niranjan")
my_friends.insert(3,"Niranjan")
print(my_friends)

# 4. remove()       - Remove the first occurrence of an element
my_friends.remove("Niranjan")
print(my_friends)

# 5. pop()          - Remove and return an element
name = my_friends.pop()
print(name)
# 6. clear()        - Remove all elements
my_friends.clear()
print(my_friends)

# 7. index()        - Find the index of an element
my_friends.extend(friends)
ind = my_friends.index("Prathap")
print(ind)

# 8. count()        - Count occurrences of an element
my_friends.append("Prathap")
print(my_friends)
count_name = my_friends.count("Prathap")
print(count_name)

# 9. sort()         - Sort the original list
print(f"My friends: {my_friends}")
print(f"My friends sorted: {sorted(my_friends)}")

# 10. reverse()     - Reverse the original list

# reverse()  - Reverses the original list in place and returns None.
# reversed() - Returns a reverse iterator without modifying the original list.
#              Use list(reversed(my_list)) to get a reversed list.

my_friends.reverse()
print(f"My friends reversed: {my_friends}")

print(f"My friends reversed: {list(reversed(my_friends))}")

# 11. copy()        - Create a shallow copy of a list
homies = my_friends.copy()
print(f"Homies copied from friend list: {homies}")

# 2. BUILT-IN FUNCTIONS
# ---------------------
# 1. len()          - Find the number of elements
# 2. max()          - Find the largest element
# 3. min()          - Find the smallest element
# 4. sum()          - Calculate the sum of elements
# 5. sorted()       - Return a new sorted list
# 6. any()          - Check if at least one element is True
# 7. all()          - Check if all elements are True
# 8. enumerate()    - Iterate with index and element
# 9. reversed()     - Iterate through elements in reverse order


# 3. LIST OPERATIONS
# ------------------
# 1. Indexing
# 2. Negative indexing
# 3. Slicing
# 4. Updating list elements
# 5. List concatenation (+)
# 6. List repetition (*)
# 7. Membership operators (in, not in)
# 8. List unpacking
# 9. Nested lists
# 10. List comprehension
# 11. zip() with lists


# 4. PRACTICE EXERCISES
# ---------------------
# 1. Create a list and add three elements using append().
# 2. Add multiple elements using extend().
# 3. Insert an element at a given position.
# 4. Remove an element using remove() and pop().
# 5. Find the index of a particular element.
# 6. Count the occurrences of an element.
# 7. Sort a list in ascending and descending order.
# 8. Find the largest and smallest elements.
# 9. Find the sum and average of list elements.
# 10. Reverse a list without using reverse().
# 11. Create a copy of a list and modify the copy.
# 12. Remove duplicate elements from a list.
# 13. Find the second-largest unique element.
# 14. Find common elements between two lists.
# 15. Merge two sorted lists.
# 16. Rotate a list by k positions.
# 17. Find the frequency of each element.
# 18. Separate even and odd numbers.
# 19. Find all pairs whose sum equals a target.
# 20. Find the maximum subarray sum.


# ==========================================
# Write your practice code below
# ==========================================
