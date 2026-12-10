import heapq
from collections import deque

with open("in.txt") as f:
    lines = f.readlines()

grids = [[]]

for line in lines:
    if line == "\n":
        grids.append([])
    else:
        grids[-1].append(line.strip())


def distances(grid):
    dist, q = {}, deque()
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "S":
                dist[(r, c)] = 0
                q.append((r, c))
    while q:
        r, c = q.popleft()
        for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            n = (r + dr, c + dc)
            if grid[n[0]][n[1]] != "#" and n not in dist:
                dist[n] = dist[(r, c)] + 1
                q.append(n)
    return dist


result = 1

for grid in grids:
    robots = []

    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == "@":
                robots.append((r, c))

    dists = distances(grid)
    start = tuple(robots)
    h0 = max(dists[robot] for robot in start)
    queue = [(h0, h0, 0, start)]  # moves + h, h, moves, robots
    best = {start: 0}

    while queue:
        f, h, moves, robots = heapq.heappop(queue)

        if h == 0:
            result *= moves
            break

        if moves > best[robots]:
            continue

        for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            new_robots = list(robots)

            for i in range(len(robots)):
                r, c = robots[i]
                nr, nc = r + dr, c + dc

                if 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]) and grid[nr][nc] != "#":
                    new_robots[i] = (nr, nc)

            new_robots = tuple(new_robots)

            if moves + 1 < best.get(new_robots, float("inf")):
                best[new_robots] = moves + 1
                nh = max(dists[robot] for robot in new_robots)
                heapq.heappush(queue, (moves + 1 + nh, nh, moves + 1, new_robots))

print(result)
