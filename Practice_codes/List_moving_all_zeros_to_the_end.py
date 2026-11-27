nums = list((0, 1, 0, 3, 12, 0, 5))
result = list()
zero_count = 0
for num in nums:
    if num != 0:
        result.append(num)
    else:
        zero_count += 1

for _ in range(zero_count):
    result.append(0)
print(result)