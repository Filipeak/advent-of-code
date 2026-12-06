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


start_nodes = []

for node in mapping:
    if len(mapping[node]) == 2:
        start_nodes.append(node)


visited = set()


def bfs(node, depth):
    pending = deque([(node, 1)])

    while pending:
        current_node, current_depth = pending.popleft()

        if current_depth == depth:
            continue

        visited.add(current_node)

        for neighbour in mapping[current_node]:
            if neighbour not in visited:
                visited.add(neighbour)
                pending.append((neighbour, current_depth + 1))


edge = int(len(mapping) ** 0.5) - 1
all_visited = set()

for start_node in start_nodes:
    bfs(start_node, edge)

    all_visited.update(visited)
    visited.clear()


for node in mapping:
    if node not in all_visited:
        print(node)
        break
