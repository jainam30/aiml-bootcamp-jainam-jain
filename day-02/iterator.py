numbers = [1, 2, 3]

it = iter(numbers)

print(next(it))
print(next(it))
print(next(it))
print(next(it))  # Stop Iteration

it = iter([1, 2, 3])

while True:
    try:
        x = next(it)
        print(x)
    except StopIteration:
        break
