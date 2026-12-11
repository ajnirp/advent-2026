ADD = 0
SUB = 1
COND_ADD = 2
COND_SUB = 3
GT = 4
LT = 5

def parse_instruction(instruction: str) -> tuple:
    split = instruction.split()
    operator: str = split[3]
    value = int(split[4]) if operator == '+' else int(split[2])
    operator_enum = ADD if operator == '+' else SUB
    if len(split) == 9:
        operator_enum = COND_ADD if operator_enum == ADD else COND_SUB
        compare_value = int(split[-1])
        comparator_enum = GT if split[-2] == '>' else LT
        return (operator_enum, value, comparator_enum, compare_value)
    return (operator_enum, value)

with open(0) as file:
    instructions = [parse_instruction(line.strip()) for line in file.readlines()]

def comparison_holds(acc: int, comparator: int, compare_value: int) -> bool:
    if comparator == GT:
        return acc > compare_value
    return acc < compare_value

# Execute a parsed instruction
def exec_instruction(acc: int, instruction: tuple) -> int:
    operator = instruction[0]
    if operator in [COND_ADD, COND_SUB]:
        if not comparison_holds(acc, instruction[2], instruction[3]):
            return acc
    value = instruction[1]
    if operator in [ADD, COND_ADD]:
        acc += value
    else:
        acc = value - acc
    return acc

acc = 2026
for instruction in instructions:
    acc = exec_instruction(acc, instruction)

print(acc)  # 11223038

# Returns the number of possible values that `acc` could've had before executing
# `instruction`, given its final value.
def invert_and_exec_instruction(final: int, instruction: tuple) -> set[int]:
    operator = instruction[0]
    value = instruction[1]
    if operator == ADD:
        return set([final - value])
    elif operator == SUB:
        return set([value - final])
    # conditional operators
    comparator, compare_value = instruction[2:]
    result = set()
    if operator == COND_ADD:
        candidate = final - value  # i.e. the comparison succeeded
        # print(f'considering compare success {candidate=}')
        if comparison_holds(candidate, comparator, compare_value):
            result.add(candidate)
        candidate = final  # i.e. the comparison failed
        # print(f'considering compare fail {candidate=}')
        if not comparison_holds(candidate, comparator, compare_value):
            result.add(candidate)
    else:
        candidate = value - final  # i.e. the comparison succeeded
        # print(f'considering compare success {candidate=}')
        if comparison_holds(candidate, comparator, compare_value):
            result.add(candidate)
        candidate = final  # i.e. the comparison failed
        # print(f'considering compare fail {candidate=}')
        if not comparison_holds(candidate, comparator, compare_value):
            result.add(candidate)
    return result

acc = 2026
possibilities = [acc]
instructions.reverse()
for index, instruction in enumerate(instructions):
    new_possibilities = []
    for possibility in possibilities:
        new_possibilities.extend(invert_and_exec_instruction(possibility, instruction))
    possibilities = new_possibilities

print(len(possibilities))