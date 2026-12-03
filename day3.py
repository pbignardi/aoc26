import numpy as np

grid = []
# find coordinates from left to right, top to bottom
with open("day3.in") as f:
    for i, line in enumerate(f):
        for j, c in enumerate(line.strip()):
            if c == "#":
                grid.append((i, j))

size_i = max(i for i, _ in grid) + 1
size_j = max(j for _, j in grid) + 1

# convert grid to numpy
np_grid = np.zeros((size_i, size_j), dtype=int)
for i, j in grid:
    np_grid[i, j] = 1

# part 1
# count the number of squares with sides parallel to the axes
n_squares = 0
for i, j in grid:
    for k in np.nonzero(np_grid[i, :])[0]:
        if k > j and i + (k - j) < size_i:
            n_squares += np_grid[i + (k - j), k] and np_grid[i + (k - j), j]


print(f"Part 1 solution: {n_squares}")


# part 2
# instead of checking for squares with sides parallel to the axes
# check the diagonals of the squares and verify that the other two corners
# are in the grid

n_squares = 0
for n, (i1, j1) in enumerate(grid):
    print(n)
    for i2, j2 in grid[n + 1 :]:
        # verify the coordinates are integers
        if (i1 + i2 - j2 + j1) % 2 != 0 or (j1 + j2 - i1 + i2) % 2 != 0:
            continue

        if (i1 + i2 + j2 - j1) % 2 != 0 or (j1 + j2 + i1 - i2) % 2 != 0:
            continue

        # find the vector from (i1, j1) to (i2, j2)
        v = np.array([i2 - i1, j2 - j1])

        # midpint
        m = np.array([(i1 + i2), (j1 + j2)])

        # find the perpendicular vector
        v_perp = np.array([-v[1], v[0]])

        # find the coordinates of the other two corners of the square
        i3, j3 = (m + v_perp) // 2
        i4, j4 = (m - v_perp) // 2

        if (i3, j3) in grid and (i4, j4) in grid:
            n_squares += 1

print("Part 2 solution:", n_squares // 2)
