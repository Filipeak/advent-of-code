with open("in.txt") as f:
    lines = f.read().splitlines()

order = {v: i for i, v in enumerate("roygbv")}

for line in lines:
    counts = {}

    for waypoint in line:
        if waypoint not in counts:
            counts[waypoint] = 0
        counts[waypoint] += 1

    pos = 0
    path = 0

    while counts:
        max_dst = 0
        max_waypoint = None

        for waypoint in counts:
            new_pos = order[waypoint]
            dst = new_pos - pos if new_pos > pos else new_pos - pos + 6

            if dst > max_dst:
                max_dst = dst
                max_waypoint = waypoint

        if max_waypoint is None:
            break

        path += max_dst + (6 * (counts[max_waypoint] - 1))
        pos = order[max_waypoint]
        del counts[max_waypoint]

    print(path)
