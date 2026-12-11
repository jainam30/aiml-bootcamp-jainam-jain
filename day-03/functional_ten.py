

from functools import reduce
from itertools import chain, accumulate
from operator import mul


# 1. Squares of only odd numbers
nums = [1, 2, 3, 4, 5]

# Loop version
out = []
for n in nums:
    if n % 2 != 0:
        out.append(n * n)
print("1. Loop:", out)

# Functional version
out = [n * n for n in nums if n % 2 != 0]
print("1. Functional:", out)

# Preference: Functional version is shorter and easier to read.


# 2. Uppercase names and remove whitespace
names = [" Rahul ", " Priya ", " Amit "]

# Loop version
out = []
for name in names:
    out.append(name.strip().upper())
print("\n2. Loop:", out)

# Functional version
out = list(map(lambda name: name.strip().upper(), names))
print("2. Functional:", out)

# Preference: Functional version avoids writing an explicit loop.


# 3. Pairwise products of two lists
a = [2, 3, 4]
b = [5, 6, 7]

# Loop version
out = []
for x, y in zip(a, b):
    out.append(x * y)
print("\n3. Loop:", out)

# Functional version
out = list(map(mul, a, b))
print("3. Functional:", out)

# Preference: Functional version is concise and uses map directly.


# 4. Words longer than 4 characters
words = ["apple", "cat", "banana", "dog", "mango"]

# Loop version
out = []
for word in words:
    if len(word) > 4:
        out.append(word)
print("\n4. Loop:", out)

# Functional version
out = list(filter(lambda word: len(word) > 4, words))
print("4. Functional:", out)

# Preference: Functional version clearly expresses the filtering condition.


# 5. Product of all numbers using reduce
nums = [2, 3, 4, 5]

# Loop version
result = 1
for n in nums:
    result *= n
print("\n5. Loop:", result)

# Functional version
result = reduce(mul, nums, 1)
print("5. Functional:", result)

# Preference: Functional version is shorter for reducing values into one result.


# 6. Total price from a list of dictionaries
products = [
    {"name": "Laptop", "price": 50000},
    {"name": "Mouse", "price": 1000},
    {"name": "Keyboard", "price": 2000}
]

# Loop version
total = 0
for item in products:
    total += item["price"]
print("\n6. Loop:", total)

# Functional version
total = sum(map(lambda item: item["price"], products))
print("6. Functional:", total)

# Preference: Functional version is concise for calculating a total.


# 7. Flatten a nested list
nested = [[1, 2], [3, 4], [5]]

# Loop version
out = []
for sublist in nested:
    for n in sublist:
        out.append(n)
print("\n7. Loop:", out)

# Functional version
out = list(chain.from_iterable(nested))
print("7. Functional:", out)

# Preference: Functional version is cleaner for flattening nested lists.


# 8. Map each string to its length
words = ["Python", "Java", "AI"]

# Loop version
out = {}
for word in words:
    out[word] = len(word)
print("\n8. Loop:", out)

# Functional version
out = {word: len(word) for word in words}
print("8. Functional:", out)

# Preference: Functional version is shorter and easy to understand.


# 9. Remove all falsy values
values = [10, 0, "Hello", "", None, [], 25, False]

# Loop version
out = []
for value in values:
    if value:
        out.append(value)
print("\n9. Loop:", out)

# Functional version
out = list(filter(None, values))
print("9. Functional:", out)

# Preference: Functional version is simpler when removing all falsy values.


# 10. Running total
nums = [1, 2, 3]

# Loop version
out = []
total = 0
for n in nums:
    total += n
    out.append(total)
print("\n10. Loop:", out)

# Functional version
out = list(accumulate(nums))
print("10. Functional:", out)

# Preference: Functional version is better because accumulate handles running totals directly.