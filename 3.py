with open('3.txt', 'r') as file:
    grid = [line.strip() for line in file.readlines()]

trees = []
for row in range(len(grid)):
    for col in range(len(grid[0])):
        if grid[row][col] == '#':
            trees.append((row, col))

num_squares = 0
for i in range(len(trees)):
    for j in range(i+1, len(trees)):
        (r1, c1), (r2, c2) = trees[i], trees[j]

        # To prevent double-counting, we only consider top-left + bottom-right
        # by retaining the signs of the row diff and col diff.
        rdiff = r2 - r1
        cdiff = c2 - c1
        if not (rdiff == cdiff != 0):
            continue

        if grid[r2][c1] == grid[r1][c2] == '#':
            num_squares += 1

print(num_squares)  # 329

def rotate_vector_cw(a, b):
    return b, -a

# (r, c) = coordinates of current point
# (dr, dc) = vector from previous point to current point
# Returns coordinates of the next point in the square.
def next_point(r, c, dr, dc):
    return r+dc, c-dr

# Returns True iff (r, c) is a valid coordinate in the grid.
def in_grid(r, c, grid):
    return 0 <= r < len(grid) and 0 <= c < len(grid[0])

# Returns True iff (r1, c1) and (r2, c2) are two consecutive vertices on a
# square in the grid. 
def is_square(r1, c1, r2, c2, grid):
    r_prev, c_prev = r1, c1
    r_curr, c_curr = r2, c2
    for _ in range(2):
        r_next, c_next = next_point(r_curr, c_curr, r_curr - r_prev, c_curr - c_prev)
        if not in_grid(r_next, c_next, grid):
            return False
        if grid[r_next][c_next] != '#':
            return False
        r_prev, c_prev = r_curr, c_curr
        r_curr, c_curr = r_next, c_next
    return True

tilted_squares = 0
for i in range(len(trees)):
    for j in range(i+1, len(trees)):
        (r1, c1), (r2, c2) = trees[i], trees[j]

        # Ignore axis-aligned squares. We already counted those.
        if r2 == r1 or c2 == c1:
            continue

        # We only count squares for which r2 > r1. This counts each square
        # twice, whether c1 > c2 or c1 < c2. We'll later divide by 2.
        if r2 - r1 < 0:
            continue

        tilted_squares += is_square(r1, c1, r2, c2, grid)

assert(tilted_squares % 2 == 0)
num_squares += (tilted_squares // 2)
print(num_squares)  # 1622