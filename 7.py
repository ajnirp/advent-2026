import typing
import sys

sys.setrecursionlimit(30)

with open(0) as file:
    lines = [line.strip() for line in file.readlines()]

BETWEEN = 0
EXACT = 1
OFFSET = 2

class Vec2(typing.NamedTuple):
    x: int
    y: int

    def __str__(self):
        return f'{self.x},{self.y}'

    @classmethod
    def zero(cls):
        return Vec2(0, 0)

instructions = {}
reverse_map = {}
for line in lines:
    key, *rest = line.split()
    val = None
    if rest[1] == 'between':
        val = (BETWEEN, rest[2], rest[4])
    elif rest[1] == 'at':
        x, y = rest[2].split(',')
        val = (EXACT, Vec2(int(x), int(y)))
    else:
        dx, dy = rest[1].split(',')
        val = (OFFSET, rest[-1], Vec2(int(dx), int(dy)))
    instructions[key] = val
    reverse_map[val] = key

def between(pos1: Vec2, pos2: Vec2) -> Vec2:
    return Vec2((pos1.x+pos2.x)//2, (pos1.y+pos2.y)//2)

def offset(pos: Vec2, dv: Vec2) -> Vec2:
    return Vec2(pos.x+dv.x, pos.y+dv.y)

def position(key: str, instructions: dict[str, tuple]) -> Vec2:
    instruction = instructions[key]
    if instruction[0] == BETWEEN:
        first, second = instruction[1], instruction[2]
        return between(position(first, instructions), position(second, instructions))
    elif instruction[0] == EXACT:
        return instruction[1]
    else:
        origin = position(instruction[1], instructions)
        return offset(origin, instruction[2])

print(position('SHOVEL', instructions))  # 17517,15487

class EvaluateResult(typing.NamedTuple):
    ret: Vec2
    success: bool

    @classmethod
    def failed(cls):
        return EvaluateResult(Vec2.zero(), False)

def evaluate(item: str | tuple, instructions: dict[str, tuple], reverse_map: dict[tuple, str]) -> EvaluateResult:
    print(f'{item=}')

    # key
    if type(item) is str:
        if key not in instructions:
            return EvaluateResult.failed()
        return evaluate(instructions[key], instructions, reverse_map)

    # instruction
    instruction = typing.cast(tuple, item)
    if instruction[0] == BETWEEN:
        first_result = evaluate(instruction[1], instructions, reverse_map)
        second_result = evaluate(instruction[2], instructions, reverse_map)
        if first_result.success and second_result.success:
            return EvaluateResult(between(first_result.ret, second_result.ret), True)
        if instruction not in reverse_map:
            return EvaluateResult.failed() 
        return evaluate(reverse_map[instruction], instructions, reverse_map)
    elif instruction[0] == EXACT:
        return EvaluateResult(instruction[1], True)
    else:
        origin = evaluate(item[1], instructions, reverse_map)
        if origin.success:
            return EvaluateResult(offset(origin.ret, instruction[2]), True)
        if instruction not in reverse_map:
            return EvaluateResult.failed() 
        return evaluate(reverse_map[instruction], instructions, reverse_map)

print(evaluate('X', instructions, reverse_map))  # recursion depth exceeded. TODO⌈