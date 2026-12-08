import copy

with open(0) as file:
    data = file.readlines()

seed = data[0].strip().split()[1]
start = int(data[1].strip().split()[2])
length = int(data[2].strip().split()[2])

print(f'{seed=} {start=} {length=}')

step = 1
password = copy.deepcopy(seed)
while True:
    slice_start = 2*step-2
    slice_end = step-2
    slice_str = ''.join(password[i] for i in range(slice_start, slice_end, -1))
    password += slice_str
    step += 1
    if len(password) >= start + length:
        print("reached desired length")
        break

print(password[start-1:start-1+length])  # tbqvkptbqjfqvftb
