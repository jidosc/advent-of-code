import math

inp = open("2026/day8.txt").readlines()


seed = inp[0].split()[-1]
start = int(inp[1].split()[-1])
length = int(inp[2].split()[-1])

def part1():
    global seed
    i = 0
    while len(seed) < start + length:
        part = seed[i:i+i+1][::-1]
        seed += part
        i += 1
    print(seed[start-1:start+length-1])


def triangle(n):
    if n == 0: return 0
    if n < 0: raise Exception
    return n * (n + 1) / 2

def smallest_possible(pos, seed_length):
    N = math.ceil(math.sqrt(2 * pos))
    if seed_length >= pos:
        return 0
    while True:
        if seed_length + triangle(N) < pos:
            raise Exception
        elif seed_length + triangle(N-1) >= pos:
            N = N - 1
            if N == 1:
                break
        else:
            break
    return int(N)

passw = ""
for i in range(length):
    pos = start + i
    N = int(smallest_possible(pos, len(seed)))
    offset = len(seed) + int(triangle(N)) - pos
    while N + offset > len(seed):
        pos = N + offset
        N = int(smallest_possible(pos, len(seed)))
        offset = len(seed) + int(triangle(N)) - pos
    passw += seed[N + offset - 1]
        
print(passw)