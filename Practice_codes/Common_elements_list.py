list1 = list((1, 2, 3, 4, 5))
list2 = list((4, 5, 6, 7, 8))

common = list()

for num in list1:
    if num in list2 and num not in common:
        common.append(num)

print("Common elements:", common)