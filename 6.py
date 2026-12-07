from collections import defaultdict
from typing import Callable, Generic, NamedTuple, TypeVar

with open('6.txt', 'r') as file:
    lines = file.readlines()

nbrs = defaultdict(list)
num_nbrs = defaultdict(int)
for line in lines:
    src, dsts = line.strip().split('-')
    for dst in dsts.split(','):
        # Assumption: every connection is listed only once in the input
        nbrs[src].append(dst)
        num_nbrs[src] += 1
        nbrs[dst].append(src)
        num_nbrs[dst] += 1

if len(nbrs) % 2 == 0:
    raise ValueError("Error: total number of nodes is even")

target_steps = len(nbrs) ** 0.5
if int(target_steps) != target_steps:
    raise ValueError("Error: total number of nodes is not a square number")
target_steps = int(target_steps) - 1

has_exactly_two_nbrs = []
for node in num_nbrs:
    if num_nbrs[node] == 2:
        has_exactly_two_nbrs.append(node)
if len(has_exactly_two_nbrs) != 4:
    raise ValueError("Error: expected exactly 4 nodes that have exactly 2 neighbors")

T = TypeVar("T")

# Item in a BFS queue.
# https://stackoverflow.com/a/50531189 for guidance on using generic NamedTuple.
class QueueItem(NamedTuple, Generic[T]):
    node: T  # node value
    steps: int  # minimum steps to reach this node from the start node of a BFS.⌈

# Returns the set of nodes that are exactly `max_steps` from `start`. Uses BFS.
# `get_nbrs` is a function that specifies how to find neighbors of a node.
def find_wave(start: T , get_nbrs: Callable, target_steps: int) -> set[T]:
    queue: list[QueueItem] = [QueueItem(start, 0)]
    seen: set[T] = set([start])
    while queue:
        new_queue: list[QueueItem] = []
        for item in queue:
            for nbr in get_nbrs(item[0]):
                if nbr in seen:
                    continue
                else:
                    seen.add(nbr)
                    new_queue.append(QueueItem(nbr, item.steps+1))
        queue = new_queue
        if queue and queue[0].steps == target_steps:
            return set(item.node for item in queue)
    return set()

# TODO: make this work with a generator
def intersect_sets(ls: list[set[T]]) -> set[T]:
    if not ls:
        return set()
    result = ls[0]
    for i in range(1, len(ls)):
        result &= ls[i]
    return result

# Run BFS from each corner node for sqrt(num nodes) - 1 steps.
# The node common to all 4 sets is the central node.
waves = list(map(lambda start: find_wave(start, lambda x: nbrs[x], target_steps), has_exactly_two_nbrs))
central_node_set = intersect_sets(waves)

if len(central_node_set) != 1:
    raise ValueError("Error: expected exactly one central node")
central_node = list(central_node_set)[0]
print(central_node)  # 1657

def find_shortest_path_length(start: T, goal: T, nbrs: dict[T, list[T]]) -> int:
    queue: list[QueueItem] = [QueueItem(start, 0)]
    seen: set[T] = set([start])
    while queue:
        new_queue: list[QueueItem] = []
        for item in queue:
            for nbr in nbrs[item.node]:
                if nbr in seen:
                    continue
                elif nbr == goal:
                    return item.steps+1
                else:
                    seen.add(nbr)
                    new_queue.append(QueueItem(nbr, item.steps+1))
        queue = new_queue
    # There isn't a path from `start` to `goal`. Shouldn't happen in this graph,
    # which is just one connected component.
    return -1

COORDS = {
    '1': (47, 30),
    '2': (29, 59),
    '3': (56, 35),
}

def get_manhattan_nbrs(pair):
    x, y = pair
    direction = [0, 1, 0, -1, 0]
    for i in range(4):
        yield x+direction[i], y+direction[i+1]

distances = {start: find_shortest_path_length(start, '2026', nbrs) for start in COORDS}
print(f'{COORDS=}')
print(f'{distances=}')
waves = [find_wave(COORDS[start], get_manhattan_nbrs, distances[start]) for start in COORDS]
print(intersect_sets(waves))  # Multiple. And interestingly it's the same for waves[:2]. It's unique for the smaller test case. Need a different algo? TODO

# TODO: figure out the four corners using their distances to the 1, 2, 3 lights, and then go from there?