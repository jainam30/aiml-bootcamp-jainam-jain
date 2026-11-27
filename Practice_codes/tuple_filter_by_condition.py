coordinates = list(((1, 2), (-3, 4), (5, -1), (0, 0), (2, 8)))

valid_coords = list()

for x, y in coordinates:
    if x >= 0 and y >= 0:
        valid_coords.append((x, y))

print(valid_coords)