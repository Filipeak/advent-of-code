with open("in.txt", 'r') as f:
    nums = [int(line) for line in f.readlines()]

freqs = {}

for n in nums:
    if n in freqs:
        freqs[n] += 1
    else:
        freqs[n] = 1

common = sorted(freqs.items(), key=lambda x: x[1], reverse=True)

ans = common[-1][0] * common[-2][0] * common[-3][0]

print(ans)
