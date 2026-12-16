# Write a function that takes a dictionary and a key as input
# and returns the value associated with the key.
# Use try, except, and finally blocks to handle KeyError
# if the key is not found in the dictionary
# and print an appropriate message.

def get_dict_value(d, key):
    try:
        value = d[key]
    except KeyError as e:
        print(f"Error: {e}")
        value = None
    finally:
        print("Execution complete.")
    return value

# Test
d = {'a': 1, 'b': 2, 'c': 3}
print(get_dict_value(d, 'b'))  # 2
print(get_dict_value(d, 'x'))  # None