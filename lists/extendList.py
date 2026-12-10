# 2. Add multiple elements using extend().
my_list = ['apple', 'banana', 'orange']
new_list = ['grape','mango','pineapple']
print(f"List 1: {my_list}")
print(f"List 2: {new_list}")
new_list.extend(my_list)
print(f"List 3 after extending: {new_list}")
