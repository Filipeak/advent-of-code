with open("in.txt") as f:
    lines = f.read().splitlines()


coords = {}
matrix_mapping = {}
matrix_iter = 0


def parse_coord(coord_str):
    x, y = coord_str.split(",")
    return (int(x), int(y))


def update_matrix_mapping(key):
    global matrix_iter

    if key not in matrix_mapping:
        matrix_mapping[key] = matrix_iter
        matrix_iter += 1


for line in lines:
    data = line.split(" ")
    payload = None

    if 'at' in data:
        payload = ('at', parse_coord(data[3]))
    elif 'from' in data:
        payload = ('from', data[4], parse_coord(data[2]))
        update_matrix_mapping(data[4])
    else:
        payload = ('between', data[3], data[5])
        update_matrix_mapping(data[3])
        update_matrix_mapping(data[5])

    key = data[0]
    update_matrix_mapping(key)

    if key not in coords:
        coords[key] = []

    coords[key].append(payload)


def solve_coord(idx):
    A = []
    y = []

    for coord in coords:
        for payload in coords[coord]:
            row = [0] * matrix_iter
            res = 0

            if payload[0] == 'at':
                row[matrix_mapping[coord]] = 1
                res = payload[1][idx]
            elif payload[0] == 'from':
                row[matrix_mapping[coord]] = 1
                row[matrix_mapping[payload[1]]] = -1
                res = payload[2][idx]
            else:
                row[matrix_mapping[coord]] = 2
                row[matrix_mapping[payload[1]]] = -1
                row[matrix_mapping[payload[2]]] = -1
                res = 0

            A.append(row)
            y.append(res)

    # Solve Ax = y using numpy
    from numpy.linalg import lstsq

    x, *_ = lstsq(A, y)

    return int(round(x[matrix_mapping["X"]], 2))


print(f"{solve_coord(0)},{solve_coord(1)}")
