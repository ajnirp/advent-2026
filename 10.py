with open(0) as file:
    grids = [grid.strip().split('\n') for grid in file.read().split('\n\n')]

def print_grid(grid):
    for row in grid:
        print(row)

def find_robots(grid):
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == '@':
                yield (row, col)

DIR = [1, 0, -1, 0, 1]

def nbrs(r, c):
    for i in range(4):
        yield r+DIR[i], c+DIR[i+1]

def in_grid(r, c, grid):
    return 0 <= r < len(grid) and 0 <= c < len(grid[0])

def shortest_path_length(start, grid):
    queue: list[tuple[int, int, int]] = [(start[0], start[1], 0)]
    seen = set()
    while queue:
        new_queue: list[tuple[int, int, int]] = []
        for r, c, distance in queue:
            for nr, nc in nbrs(r, c):
                if not in_grid(nr, nc, grid):
                    continue
                if (nr, nc) in seen:
                    continue
                if grid[nr][nc] in '#@':  # occupied already
                    continue
                if grid[nr][nc] == 'S':
                    return distance + 1
                seen.add((nr, nc))
                new_queue.append((nr, nc, distance + 1))
        queue = new_queue
    return -1  # unreachable

def sum_of_shortest_paths(grid):
    return sum(shortest_path_length(start, grid) for start in find_robots(grid))

result = 1
for grid in grids:
    result *= sum_of_shortest_paths(grid)
print(result)  # 36457574400