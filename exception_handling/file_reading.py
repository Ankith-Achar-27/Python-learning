# Write a function that reads the contents of a file named `data.txt`.
# Use try, except, and finally blocks to handle file not found errors
# and ensure the file is properly closed.

def read_file(filename):
    try:
        with open(filename, 'r') as file:
            content = file.read()
            return content

    except FileNotFoundError as e:
        print(f"Error: {e}")

    finally:
        try:
            file.close()
        except NameError:
            pass

# Test
print(read_file('data.txt'))

# Error: [Errno 2] No such file or directory: 'data.txt'
# None