from math import ceil


with open("in.txt") as f:
    lines = f.read().splitlines()

password = lines[0].split(' ')[1]
start = int(lines[1].split(' ')[2]) + 100000000000000
length = int(lines[2].split(' ')[2])


def check_char(pos):
    if pos <= len(password):
        return password[pos - 1]

    pass_offset = len(password)
    corrected_pos = pos - pass_offset
    step = ceil((-1 + (1 + 8 * corrected_pos)**0.5) / 2)
    step_offset = corrected_pos - (step * (step - 1)) // 2 - 1
    next_check = step - 1 + step - step_offset

    return check_char(next_check)


result = ""

for i in range(start, start + length):
    result += check_char(i)

print(result)
