nums = list((12, 7, 9, 24, 33, 40, 18))
count_even = sum(1 for num in nums if num % 2 == 0)
count_odd = sum(1 for num in nums if num % 2 != 0)
print("Even:", count_even, "Odd:", count_odd)