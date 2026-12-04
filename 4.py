import math

with open('4.txt', 'r') as file:
    codes = [line.strip() for line in file.readlines()]

def min_instructions(code):
    unique_letters = set(char for char in code if char != '?')
    # Easy early exit: these will always be satisfiable with `window_len == 1`.
    if len(unique_letters) < 2:
        return 1
    window_len = 2
    for window_len in range(2, len(code)+1):
        num_rows = math.ceil(len(code) / window_len)
        # We reshape the code into a grid, like `window_len ⍴ code` in APL. Then
        # we check if all columns are satisfied. A column is satisfied if
        # there's at most 1 unique non-? letter in it. We're looking for the
        # minimum window length for which all columns are satisfied.
        all_cols_satisfied = True
        for col_idx in range(window_len):
            unique_letters_in_col = set()
            for row_idx in range(num_rows):
                index = row_idx*window_len + col_idx
                # Handle the all-too-common case of when `len(code)` is not
                # divisible by `window_len`.
                if index >= len(code):
                    break
                letter = code[index]
                if letter == '?':
                    continue
                unique_letters_in_col.add(letter)
            if len(unique_letters_in_col) >= 2:
                all_cols_satisfied = False
                break
        if all_cols_satisfied:
            return window_len
    # This is unreachable, just added this to make the typechecker happy.
    return window_len

print(sum(map(min_instructions, codes)))  # 7995

big_code = ''.join(codes)
print(min_instructions(big_code))  # 1813