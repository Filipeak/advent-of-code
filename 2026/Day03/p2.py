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
    trees = []

    for row in range(len(m)):
        for col in range(len(m[row])):
            if m[row][col] == '#':
                trees.append((row, col))

    squares = set()

    while trees:
        r, c = trees.pop(0)

        for offset1 in range(max(r, len(m) - r - 1, c, len(m[0]) - c - 1) + 1):
            for offset2 in range(max(r, len(m) - r - 1, c, len(m[0]) - c - 1) + 1):
                dr, dc = (+1, +1)

                for dir in [+1, -1]:
                    p0 = (r, c)
                    p1 = (r + dr * offset1, c - dir * offset2)
                    p2 = (r + dir * offset2, c + dc * offset1)
                    p3 = (r + dr * offset1 + dir * offset2, c + dc * offset1 - dir * offset2)

                    if p1 in trees and p2 in trees and p3 in trees:
                        squares.add((p0, p1, p2, p3))

    print(len(squares))
