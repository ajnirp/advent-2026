from collections import Counter

COLORS = 'roygbv'
INDICES = {color:index for index, color in enumerate(COLORS)}

with open('2.txt', 'r') as file:
    instructions = file.read().strip()

position = distance = 0
for instruction in instructions:
    new_position = INDICES[instruction]
    if new_position == position:
        distance += len(COLORS)
    else:
        distance += (new_position - position) % len(COLORS)
    position = new_position

print(distance)  # 3315

counter = Counter(instructions)
position = distance = 0
while counter:
    color = COLORS[position]
    found_any_target = False
    for diff in range(len(COLORS), 0, -1):
        target_position = (position + (diff % len(COLORS))) % len(COLORS)
        target_color = COLORS[target_position]
        if target_color in counter and counter[target_color] > 0:
            found_any_target = True
            distance += diff
            position = target_position
            counter[target_color] -= 1
            break
    if not found_any_target:
        break

print(distance)  # 5407