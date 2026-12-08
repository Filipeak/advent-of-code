with open("in.txt") as f:
    lines = f.read().splitlines()

password = lines[0].split(' ')[1]
start = int(lines[1].split(' ')[2])
length = int(lines[2].split(' ')[2])

step = 1

while len(password) < start + length:
    password += password[step-1:step+step-1][::-1]
    step += 1

print(password[start-1:start+length-1])
