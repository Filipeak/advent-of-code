with open("in.txt") as f:
    lines = f.read().splitlines()

order = {v: i for i, v in enumerate("roygbv")}

for line in lines:
    path = 0
    pos = 0

    for waypoint in line:
        new_pos = order[waypoint]
        path += new_pos - pos if new_pos > pos else new_pos - pos + 6
        pos = new_pos

    print(path)
