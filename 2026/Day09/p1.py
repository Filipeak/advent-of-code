with open("in.txt") as f:
    grid = [[c for c in l] for l in f.read().splitlines()]


while True:
    added = 0

    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == '.':
                neighbours = [0, 0, 0, 0]  # Left, Right, Up, Down; 0 = block, 1 = ., 2 = must be connected

                if c > 0 and (grid[r][c - 1] == '.' or grid[r][c - 1] == 'F' or grid[r][c - 1] == 'L' or grid[r][c - 1] == '-'):
                    neighbours[0] = 1 if grid[r][c - 1] == '.' else 2

                if c < len(grid[0]) - 1 and (grid[r][c + 1] == '.' or grid[r][c + 1] == '7' or grid[r][c + 1] == 'J' or grid[r][c + 1] == '-'):
                    neighbours[1] = 1 if grid[r][c + 1] == '.' else 2

                if r > 0 and (grid[r - 1][c] == '.' or grid[r - 1][c] == '7' or grid[r - 1][c] == 'F' or grid[r - 1][c] == '|'):
                    neighbours[2] = 1 if grid[r - 1][c] == '.' else 2

                if r < len(grid) - 1 and (grid[r + 1][c] == '.' or grid[r + 1][c] == 'J' or grid[r + 1][c] == 'L' or grid[r + 1][c] == '|'):
                    neighbours[3] = 1 if grid[r + 1][c] == '.' else 2

                potential_cells = []

                if neighbours[0] >= 1 and neighbours[2] >= 1 and neighbours[1] <= 1 and neighbours[3] <= 1:
                    potential_cells.append('J')
                if neighbours[0] >= 1 and neighbours[3] >= 1 and neighbours[1] <= 1 and neighbours[2] <= 1:
                    potential_cells.append('7')
                if neighbours[1] >= 1 and neighbours[2] >= 1 and neighbours[0] <= 1 and neighbours[3] <= 1:
                    potential_cells.append('L')
                if neighbours[1] >= 1 and neighbours[3] >= 1 and neighbours[0] <= 1 and neighbours[2] <= 1:
                    potential_cells.append('F')
                if neighbours[0] >= 1 and neighbours[1] >= 1 and neighbours[2] <= 1 and neighbours[3] <= 1:
                    potential_cells.append('-')
                if neighbours[2] >= 1 and neighbours[3] >= 1 and neighbours[0] <= 1 and neighbours[1] <= 1:
                    potential_cells.append('|')

                if len(potential_cells) == 1:
                    grid[r][c] = potential_cells[0]
                    added += 1

    if added == 0:
        break


ratings = {'.': 0, '#': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
result = 0

for r in range(len(grid)):
    for c in range(len(grid[0])):
        val = ratings[grid[r][c]]
        factor = 1 + r + c * 1000
        final = val * factor
        result += final

print(result)
