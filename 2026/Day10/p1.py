import heapq

with open("in.txt") as f:
    lines = f.readlines()

grids = [[]]

for line in lines:
    if line == "\n":
        grids.append([])
    else:
        grids[-1].append(line.strip())

result = 1

for grid in grids:
    robots = []

    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == "@":
                robots.append((r, c))

    moves = 0

    for robot in robots:
        visited = set()
        queue = [(0, robot)]

        while queue:
            dist, (r, c) = heapq.heappop(queue)

            if grid[r][c] == "S":
                moves += dist
                break

            visited.add((r, c))

            for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                nr, nc = r + dr, c + dc

                if 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]) and grid[nr][nc] != "#" and (nr, nc) not in visited:
                    heapq.heappush(queue, (dist + 1, (nr, nc)))

    result *= moves

print(result)
