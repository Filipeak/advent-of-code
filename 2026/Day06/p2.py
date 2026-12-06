from collections import deque


with open("in.txt") as f:
    lines = f.read().splitlines()


mapping = {}


for line in lines:
    s1 = line.split('-')
    node = int(s1[0])
    s2 = s1[1].split(',')
    neighbours = [int(x) for x in s2]

    if node not in mapping:
        mapping[node] = []

    mapping[node].extend(neighbours)

    for neighbour in neighbours:
        if neighbour not in mapping:
            mapping[neighbour] = []
        mapping[neighbour].append(node)


start_node = None
border_nodes = []

for node in mapping:
    if not start_node and len(mapping[node]) == 2:
        start_node = node
    elif len(mapping[node]) <= 3:
        border_nodes.append(node)

edge = int(len(mapping) ** 0.5)

grid = [[-1 for _ in range(edge)] for _ in range(edge)]
grid[0][0] = start_node

visited = set()
visited.add(start_node)

for r in range(edge):
    for c in range(edge):
        if r == 0 and c == 0:
            continue

        if r == 0:
            # First row, take from left
            left_node = grid[r][c - 1]

            for neighbour in mapping[left_node]:
                if neighbour in border_nodes and neighbour not in visited:
                    grid[r][c] = neighbour
                    visited.add(neighbour)
                    break
        elif c == 0:
            # First column, take from above
            above_node = grid[r - 1][c]

            for neighbour in mapping[above_node]:
                if neighbour in border_nodes and neighbour not in visited:
                    grid[r][c] = neighbour
                    visited.add(neighbour)
                    break
        else:
            # Take from left and above
            left_node = grid[r][c - 1]
            above_node = grid[r - 1][c]

            left_neighbours = set()
            above_neighbours = set()

            for neighbour in mapping[left_node]:
                if neighbour not in visited:
                    left_neighbours.add(neighbour)

            for neighbour in mapping[above_node]:
                if neighbour not in visited:
                    above_neighbours.add(neighbour)

            for neighbour in left_neighbours:
                if neighbour in above_neighbours:
                    grid[r][c] = neighbour
                    visited.add(neighbour)
                    break


final_node = None

for r in range(edge):
    for c in range(edge):
        node = grid[r][c]

        if node == 1 or node == 2 or node == 3 or node == 2026:
            print(node, r, c)

            if node == 2026:
                final_node = (r, c)

# TODO: Solve system of 6 equations of type A * X + B = Y, where A and B are unknowns, X are current positions, Y are desired positions, A and B are transformations.

print(f"{final_node[0] + 20},{final_node[1] + 26}")
