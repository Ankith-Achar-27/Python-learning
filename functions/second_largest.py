# Find the second-largest unique element

def second_largest(numbers):
   first_max = float('-inf')
   second_max = float('-inf')

   for number in numbers:
       if number > first_max:
           second_max = first_max
           first_max = number

       elif second_max < number < first_max:
           second_max = number

   if second_max == float('-inf'):
       return None

   return second_max

numbers = list(map(int, input("Enter a list of numbers (comma separated): ").split()))

print(f"Second largest: {second_largest(numbers)}")