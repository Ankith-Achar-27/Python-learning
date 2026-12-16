# Write a function that takes a list of integers and returns their sum.
# Use try, except, and finally blocks to handle TypeError
# if a non-integer value is encountered and print an appropriate message.

def sum_list(lst):
    total = 0
    try:
        for item in lst:
            total += item
    except TypeError as e:
        print(f"Error: {e}")
        total = None
    finally:
        print("Execution complete.")
    return total

# Test
print(sum_list([1, 2, 3, 'a']))  # None
print(sum_list([1, 2, 3, 4]))  # 10