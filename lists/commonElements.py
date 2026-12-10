# 14. Find common elements between two lists.

list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

common_list = []

seen = set(list1)

for num in list2:
    if num in seen:
        common_list.append(num)

print(f"Common elements: {common_list}")