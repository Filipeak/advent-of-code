with open("in.txt") as f:
    lines = f.read().splitlines()

data = []

for line in lines:
    data_if = None

    if 'if' in line:
        condition = line.split('if')[1].strip()
        comparison = condition.split(' ')[1]
        value = int(condition.split(' ')[2])
        data_if = (comparison, value)

    operation = line.split(' ')[3]
    value = int(line.split(' ')[4]) if operation == '+' else int(line.split(' ')[2])
    data.append((operation, value, data_if))


def backtrack(ranges, idx):
    if idx < 0:
        return sum(hi - lo + 1 for lo, hi in ranges)

    d = data[idx]
    before = []

    for lo, hi in ranges:
        # Undo the operation on every number from lo to hi
        if d[0] == '+':
            undo_lo, undo_hi = lo - d[1], hi - d[1]
        elif d[0] == '-':
            undo_lo, undo_hi = d[1] - hi, d[1] - lo

        if d[2] is None:
            before.append((undo_lo, undo_hi))
        elif d[2][0] == '<':
            # The condition is not met (acc >= limit), so skip this operation
            before.append((max(lo, d[2][1]), hi))
            # The condition is met (acc < limit), so apply the operation
            before.append((undo_lo, min(undo_hi, d[2][1] - 1)))
        elif d[2][0] == '>':
            # The condition is not met (acc <= limit), so skip this operation
            before.append((lo, min(hi, d[2][1])))
            # The condition is met (acc > limit), so apply the operation
            before.append((max(undo_lo, d[2][1] + 1), undo_hi))

    before = [(lo, hi) for lo, hi in before if lo <= hi]   # drop empty ranges

    return backtrack(glue(before), idx - 1)


def glue(ranges):
    ranges.sort()
    glued = []

    for lo, hi in ranges:
        if glued and lo <= glued[-1][1] + 1:
            glued[-1] = (glued[-1][0], max(glued[-1][1], hi))
        else:
            glued.append((lo, hi))
    return glued


print(backtrack([(2026, 2026)], len(data) - 1))


# backtracked = set()
# cache = set()

# def backtrack(acc, idx):
#     if (acc, idx) in cache:
#         return

#     cache.add((acc, idx))

#     if idx < 0:
#         backtracked.add(acc)
#         return

#     d = data[idx]

#     if d[2] is None:
#         if d[0] == '+':
#             acc = acc - d[1]
#         elif d[0] == '-':
#             acc = d[1] - acc

#         backtrack(acc, idx - 1)
#     else:
#         # The condition is not met, so skip this operation
#         if d[2][0] == '<':
#             if acc >= d[2][1]:
#                 backtrack(acc, idx - 1)
#         elif d[2][0] == '>':
#             if acc <= d[2][1]:
#                 backtrack(acc, idx - 1)

#         # The condition is met, so apply the operation
#         if d[0] == '+':
#             acc = acc - d[1]
#         elif d[0] == '-':
#             acc = d[1] - acc

#         # Check if the condition is met before backtracking
#         if d[2][0] == '<':
#             if acc < d[2][1]:
#                 backtrack(acc, idx - 1)
#         elif d[2][0] == '>':
#             if acc > d[2][1]:
#                 backtrack(acc, idx - 1)


# backtrack(2026, len(data) - 1)

# print(len(backtracked))
