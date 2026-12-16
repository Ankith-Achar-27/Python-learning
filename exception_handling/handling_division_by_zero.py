# Write a function that takes two integers as input and returns their division.
# Use try, except, and finally blocks to handle division by zero
# print an appropriate message.

def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError as e:
        print(f"Error: {e}")
        result = None
    finally:
        print("Execution complete.")
    return result

divide(1, 0)

# Error: division by zero
# Execution complete.