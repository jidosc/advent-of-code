inp = open("2026/day8.txt").readlines()

seed = inp[0].split()[-1]
start = int(inp[1].split()[-1])
length = int(inp[2].split()[-1])

i = 0
while len(seed) < start + length:
    part = seed[i:i+i+1][::-1]
    seed += part
    i += 1
print(seed[start-1:start+length-1])