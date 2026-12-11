numbers = (10, 20, 30, 40, 50)

print(numbers)
print(type(numbers))

# List
my_list = [10, 20, 30]
my_list[0] = 100  # Allowed

# Tuple
my_tuple = (10, 20, 30)
# my_tuple[0] = 100  # TypeError

a = (10)
b = (10,)

print(type(a))  # <class 'int'>
print(type(b))  # <class 'tuple'>