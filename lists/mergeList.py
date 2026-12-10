# 15. Merge two sorted lists.

list1 = [10, 20, 30, 40, 50]
list2 = [15, 20, 25, 30, 35, 40, 45]

merged_list = []

i=0
j=0

while i < len(list1) and j < len(list2):
    if list1[i] < list2[j]:
        merged_list.append(list1[i])
        i+=1
    else:
        merged_list.append(list2[j])
        j+=1
        
while i < len(list1):
    merged_list.append(list1[i])
    i+=1

while j < len(list2):
    merged_list.append(list2[j])
    j+=1

print(f"List 1 : {list1}")
print(f"List 2 : {list2}")
print(f"Merged List : {merged_list}")