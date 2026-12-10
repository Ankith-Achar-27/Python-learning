from numpy.ma.core import maximum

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

print()
