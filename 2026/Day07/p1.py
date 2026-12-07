with open("in.txt") as f:
    lines = f.read().splitlines()


def parse_coord(coord_str):
    x, y = coord_str.split(",")
    return (int(x), int(y))


coords = {}

for line in lines:
    data = line.split(" ")

    key = data[0]

    if 'at' in data:
        coords[key] = ('at', parse_coord(data[3]))
    elif 'from' in data:
        coords[key] = ('from', data[4], parse_coord(data[2]))
    else:
        coords[key] = ('between', data[3], data[5])


def get_coord(key):
    if key not in coords:
        return None

    value = coords[key]

    if value[0] == 'at':
        return value[1]
    elif value[0] == 'from':
        c = get_coord(value[1])
        return (c[0] + value[2][0], c[1] + value[2][1])
    elif value[0] == 'between':
        c1 = get_coord(value[1])
        c2 = get_coord(value[2])
        return ((c1[0] + c2[0]) // 2, (c1[1] + c2[1]) // 2)


result = get_coord("SHOVEL")
print(f"{result[0]},{result[1]}")
