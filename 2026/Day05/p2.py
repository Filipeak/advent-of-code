import sys
sys.setrecursionlimit(10000)


with open('in.txt') as f:
    buttons = [button[1:-1] for button in f.read().split(' ')]


def simulate_step(data, button):
    old_data = data
    data = str(data)

    if '*' in button:
        data = str(int(data) * int(button[1:]))
    elif '/' in button:
        data = str(int(data) // int(button[1:]))
    elif '->' in button:
        data = data.replace(button[0], button[3])
    elif 'oct' in button:
        data = str(oct(int(data)))[2:]
    elif 'bksp' in button:
        data = data[:-1] if len(data) > 1 else "0"
    else:
        data = data + button if data != "0" else button

    if len(data) > 4:
        return old_data

    return int(data)


all_numbers = set()


def explore_combinations(current):
    if current in all_numbers:
        return

    all_numbers.add(current)

    for button in buttons:
        new_number = simulate_step(current, button)
        explore_combinations(new_number)


explore_combinations(0)

print(sum(all_numbers))
