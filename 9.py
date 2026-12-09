import copy

with open(0) as file:
    grid = [[c for c in line.strip()] for line in file.readlines()]

PRINT_TIMES = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

def get_position_factor(row, col):
    return 1 + row + 1000*col

def print_time(grid):
    result = 0
    nrows, ncols = len(grid), len(grid[0])
    for row in range(nrows):
        for col in range(ncols):
            value = grid[row][col]
            if value in '.#':
                continue
            position_factor = get_position_factor(row, col)
            result += position_factor * PRINT_TIMES[value]
    return result

DIR = [-1, 0, 1, 0, -1]

def print_grid(grid):
    for row in grid:
        print(''.join(row))

def in_grid(r, c, nrows, ncols):
    return 0 <= r < nrows and 0 <= c < ncols

# Assumes that (r, c) lies in the grid and either two directions are closed
# or two directions are open (or both).
# 0 1 2 3
# N E S W
def update_cell(r, c, grid, closed: list[None | bool]):
    # Note the verbose comparisons. We can't omit them because None evaluates to False in a boolean context.
    if (closed[0] is True and closed[1] is True) or (closed[2] is False and closed[3] is False):
        grid[r][c] = '7'
    elif (closed[1] is True and closed[2] is True) or (closed[0] is False and closed[3] is False):
        grid[r][c] = 'J'
    elif (closed[2] is True and closed[3] is True) or (closed[0] is False and closed[1] is False):
        grid[r][c] = 'L'
    elif (closed[3] is True and closed[0] is True) or (closed[1] is False and closed[2] is False):
        grid[r][c] = 'F'
    elif (closed[0] is True and closed[2] is True) or (closed[1] is False and closed[3] is False):
        grid[r][c] = '-'
    elif (closed[1] is True and closed[3] is True) or (closed[2] is False and closed[0] is False):
        grid[r][c] = '|'

# None = we don't know whether this direction is closed or not.
# True = this direction is closed.
# False = this direction is open (there is a connection).
def find_closed_directions(r, c, grid):
    nrows, ncols = len(grid), len(grid[0])
    closed: list[None | bool] = [None for _ in range(4)]  # north, east, south, west
    for i in range(4):
        dr, dc = DIR[i], DIR[i+1]
        nr, nc = r+dr, c+dc
        if not in_grid(nr, nc, nrows, ncols):
            closed[i] = True
            continue
        elif grid[nr][nc] == '#':
            closed[i] = True
            continue
        elif grid[nr][nc] == '.':
            continue
        elif i == 0:  # north
            closed[i] = grid[nr][nc] in 'JL-'
        elif i == 1:  # east
            closed[i] = grid[nr][nc] in 'LF|'
        elif i == 2:  # south
            closed[i] = grid[nr][nc] in 'F7-'
        elif i == 3:  # west
            closed[i] = grid[nr][nc] in '7J|'
    return closed

def infer_traces(grid):
    nrows, ncols = len(grid), len(grid[0])
    something_changed = False
    for r in range(nrows):
        for c in range(ncols):
            if grid[r][c] != '.':
                continue
            closed = find_closed_directions(r, c, grid)
            num_open = num_closed = 0
            for item in closed:
                if item is not None:
                    num_open += not item
                    num_closed += item
            if num_open == 2 or num_closed == 2:
                something_changed = True
                update_cell(r, c, grid, closed)
    return something_changed

def infer_until_no_progress(grid):
    while infer_traces(grid):
        pass

grid_original = copy.deepcopy(grid)

infer_until_no_progress(grid)

print(print_time(grid))  # 7900614718