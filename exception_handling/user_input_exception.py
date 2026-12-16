# Write a function that prompts the user to enter an integer.
# Use try, except, and finally blocks to handle ValueError
# if the user enters a non-integer value and print an appropriate message.

def get_integer():
    try:
        value = int(input("Enter an integer: "))
    except ValueError as e:
        print(f"Error: {e}")
        value = None
    finally:
        print("Execution complete.")
    return value

# Test
print(get_integer())