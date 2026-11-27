# # List - 1. Given a list of numbers [10, 20, 30, 40, 50], write a program to calculate and print the sum and average without using sum().

# numbers = [10, 20, 30, 40, 50]
# total = 0

# for num in numbers:
#     total += num

# print("Sum:", total)
# print("Average:", total / len(numbers))

#Remove duplicates. Write a prorgram to remove duplicate elements from  [1, 2, 2, 3, 4, 4, 5] while preserving the original order.

numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print(unique_numbers) # Output: [1, 2, 3, 4, 5]