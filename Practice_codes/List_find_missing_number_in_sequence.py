nums = list((1, 2, 4, 6, 3 ))
n = len(nums) + 1

for i in range(1, n + 1):
    if i not in nums:
        print("Missing number in the sequence is:", i)
        break