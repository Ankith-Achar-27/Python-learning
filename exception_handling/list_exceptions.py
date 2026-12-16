# Write a function that takes a list and an index as input
# and returns the element at the given index.
# Use try, except, and finally blocks to handle IndexError
# if the index is out of range and print an appropriate message.

def get_list_element(lst, index):
    try:
        element = lst[index]
    except IndexError as e:
        print(f"Error: {e}")
        element = None
    finally:
        print("Execution complete.")
    return element

# Test
lst = [1, 2, 3, 4, 5]
print(get_list_element(lst, 2))  # 3
print(get_list_element(lst, 10))  # None