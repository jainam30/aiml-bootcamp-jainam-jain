def rotate_right(nums, k):
    if not nums:
        return nums

    k = k % len(nums)
    return nums[-k:] + nums[:-k]

numbers = [1, 2, 3, 4, 5]
rotated = rotate_right(numbers, 2)

print("Original :", numbers)
print("Rotated :", rotated)