# 4. Remove an element using remove() and pop().
my_list = ['apple', 'banana', 'orange','grape','pineapple','peach']
print(f"Initial List: {my_list}")
popped_element = my_list.pop()
print(f"Popped element: {popped_element}")
print(f"After pop list: {my_list}")
my_list.remove('banana')
print(f"After removing('banana') list: {my_list}")