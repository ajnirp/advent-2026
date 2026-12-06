from typing import NamedTuple

with open('5.txt', 'r') as file:
    data = file.read()

LITERAL = 0
MULTIPLY = 1
DIVIDE = 2
REPLACE = 3
BACKSPACE = 4
OCTAL = 5

def parse_raw_action(r):
    if len(r) == 1:
        return (LITERAL, int(r[0]))
    elif r[0] == '*':
        return (MULTIPLY, int(r[1]))
    elif r[0] == '/':
        return (DIVIDE, int(r[1]))
    elif r[1] == '-':
        return (REPLACE, r[0], r[3])
    elif r == 'bksp':
        return (BACKSPACE,)
    elif r == 'oct':
        return (OCTAL,)
    raise ValueError(f'Invalid action {r}')

raw_actions = [x[1:-1] for x in data.strip().split()]
ACTIONS = list(map(parse_raw_action, raw_actions))

def apply_action(value, action):
    if action[0] == LITERAL:
        return value*10 + action[1]
    elif action[0] == MULTIPLY:
        return value*action[1]
    elif action[0] == DIVIDE:
        return value//action[1]
    elif action[0] == REPLACE:
        s = str(value)
        replaced_s = ''.join(c if c != action[1] else action[2] for c in s)
        return int(replaced_s)
    elif action[0] == BACKSPACE:
        return value//10
    elif action[0] == OCTAL:
        return int(oct(value)[2:])
    else:
        raise ValueError(f'Unknown action type: {action=}')

# Item in a BFS queue.
class QueueItem(NamedTuple):
    node: int  # node value
    steps: int  # minimum steps to reach this node from `0`

# Returns the sum of values that are at most `max_steps` from `0`.
def bfs(max_steps):
    queue: list[QueueItem] = [QueueItem(0, 0)]
    seen: set[int] = set([0])
    while queue:
        new_queue: list[QueueItem] = []
        for item in queue:
            if item.steps >= max_steps:
                continue
            for action in ACTIONS:
                candidate = apply_action(item.node, action)
                if candidate in seen:
                    continue
                else:
                    seen.add(candidate)
                    new_queue.append(QueueItem(candidate, item.steps+1))
        queue = new_queue
    return sum(seen)

print(bfs(max_steps=3))  # 24395

def bfs2():
    queue: list[int] = [0]
    seen: set[int] = set([0])
    while queue:
        new_queue: list[int] = []
        for value in queue:
            for action in ACTIONS:
                candidate = apply_action(value, action)
                if candidate in seen:
                    continue
                elif candidate > 9999:
                    continue
                else:
                    seen.add(candidate)
                    new_queue.append(candidate)
        queue = new_queue
    return sum(seen)

print(bfs2())  # 41656435