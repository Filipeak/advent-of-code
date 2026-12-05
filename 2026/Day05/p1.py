with open('in.txt') as f:
    buttons = [button[1:-1] for button in f.read().split(' ')]


def simulate(buttons):
    data = "0"

    for button in buttons:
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

    return int(data)


def gen_combinations(buttons, length, result):
    if length == 0:
        yield result
        return

    for b in buttons:
        yield from gen_combinations(buttons, length - 1, result + [b])


all_numbers = set()

for x in gen_combinations(buttons, 3, []):
    all_numbers.add(simulate(x))

print(sum(all_numbers))
