with open("in.txt") as f:
    lines = f.read().splitlines()

acc = 2026

for line in lines:
    can_execute = True

    if 'if' in line:
        condition = line.split('if')[1].strip()
        comparison = condition.split(' ')[1]
        value = int(condition.split(' ')[2])

        if comparison == '<':
            can_execute = acc < value
        elif comparison == '>':
            can_execute = acc > value

    if can_execute:
        operation = line.split(' ')[3]

        if operation == '+':
            acc += int(line.split(' ')[4])
        elif operation == '-':
            acc = int(line.split(' ')[2]) - acc

print(acc)
