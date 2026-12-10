# 17. Find the frequency of each element.
numbers = [10, 20, 10, 30, 20, 10, 40, 30, 50, 20, 40, 10, 50, 30, 20]

# seen = set(numbers)
#
# for number in seen:
#     print(f"Count of {number}: {numbers.count(number)}")

freq = {}

for num in numbers:
    freq[num] = freq.get(num, 0) + 1

for key, value in freq.items():
    print(f"Count of {key}: {value}")