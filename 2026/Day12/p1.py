from heapq import heappop, heappush


with open("in.txt") as f:
    lines = f.read().splitlines()

rooms_mundane = {}
rooms_recursive = {}
last = None

for line in lines:
    if "Room" in line:
        last = line[6]
        rooms_mundane[last] = []
        rooms_recursive[last] = []
    elif line != "":
        if '#' in line or '.' in line:
            rooms_mundane[last].append(line)
        else:
            rooms_recursive[last].append(line)


dirs = [(9, 0), (9, 18), (0, 9), (18, 9)]  # left, right, up, down
# dirs = [(2, 0), (2, 4), (0, 2), (4, 2)]  # left, right, up, down

cache = {}


def find_path(room, start, end, level):
    key = (room, start, end, level)

    if key in cache:
        return cache[key]

    if level == 0:  # perform normal dijkstra
        grid = rooms_mundane[room]
        q = [(0, start)]  # cost, position
        visited = set()

        while q:
            cost, pos = heappop(q)

            if pos in visited:
                continue

            visited.add(pos)

            if pos == end:
                cache[key] = cost
                return cost

            r, c = pos
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] == '.':
                    heappush(q, (cost + 1, (nr, nc)))

    else:  # recursive dijkstra
        neighbours_dirs = [(0, -1), (0, 1), (-1, 0), (1, 0)]
        out = neighbours_dirs[dirs.index(start)]
        DONE = (99, 99)  # arbitrary position to indicate completion

        grid = rooms_recursive[room]
        q = [(0, start, (start[0] + out[0], start[1] + out[1]))]  # cost, position, prev
        visited = set()

        while q:
            cost, pos, prev = heappop(q)
            r, c = pos
            curr_dir = (prev[0] - r, prev[1] - c)  # direction we came from

            if (pos, prev) in visited:
                continue

            visited.add((pos, prev))

            if pos == DONE:            # DONE = (99, 99); check before computing curr_dir
                cache[key] = cost
                return cost

            if pos == end:
                last_leg = find_path(grid[r][c], dirs[neighbours_dirs.index(curr_dir)], end, level-1)

                if last_leg is not None:
                    heappush(q, (cost + last_leg, DONE, pos))

            for i, (dr, dc) in enumerate(neighbours_dirs):  # left, right, up, down
                nr, nc = r + dr, c + dc

                if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
                    potential_path = find_path(grid[r][c], dirs[neighbours_dirs.index(curr_dir)], dirs[i], level-1)

                    if potential_path is not None:
                        heappush(q, (cost + potential_path + 1, (nr, nc), pos))

    cache[key] = None
    return None


print(find_path('T', dirs[0], dirs[1], 9))
