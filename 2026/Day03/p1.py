with open("in.txt") as f:
    lines = f.read().splitlines()

maps = []

for line in lines:
    if line == '':
        maps.append([])
    elif len(maps) == 0:
        maps.append([line])
    else:
        maps[-1].append(line)

for m in maps:
    trees = set()

    for row in range(len(m)):
        for col in range(len(m[row])):
            if m[row][col] == '#':
                trees.add((row, col))

    squares = 0

    while trees:
        r, c = trees.pop()

        for offset in range(max(r, len(m) - r - 1, c, len(m[0]) - c - 1) + 1):
            for dr, dc in [(+1, +1), (-1, +1), (+1, -1), (-1, -1)]:
                if (r + dr * offset, c) in trees and (r, c + dc * offset) in trees and (r + dr * offset, c + dc * offset) in trees:
                    squares += 1


    print(squares)

        