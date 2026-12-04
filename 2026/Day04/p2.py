with open("in.txt") as f:
    lines = f.read().splitlines()


barcode = "".join(lines)
result = 0

for p in range(1, len(barcode) + 1):
    fixed = [None] * p

    for i, c in enumerate(barcode):
        if c == '?':
            continue

        slot = i % p

        if fixed[slot] is not None and fixed[slot] != c:
            break

        fixed[slot] = c
    else:
        result += p
        break

print(result)
