import math

input = [int(a) for a in open("day1.txt")]

def part1():
    quantities = {}

    for n in input:
        quantities[n] = quantities.get(n, 0) + 1

    top3 = []
    for k, v in quantities.items():
        if len(top3) < 3:
            top3.append((k, v))
            top3.sort(key=lambda t: t[1])
            continue
        if v > top3[0][1]:
            top3[0] = (k, v)
            top3.sort(key=lambda t: t[1])

    print(top3[0][0] * top3[1][0] * top3[2][0])


def part2():
    quantities = {}

    for n in input:
        quantities[n] = quantities.get(n, 0) + 1

    top3 = []
    for k, v in quantities.items():
        if len(top3) < 3:
            top3.append((k, v))
        elif v < top3[2][1]:
            top3[2] = (k, v)
        top3.sort(key=lambda t: t[1])
    print(top3[0][0] * top3[1][0] * top3[2][0])


quantities = {}
for n in input:
    quantities[n] = quantities.get(n, 0) + 1 
print(math.prod(a[0] for a in sorted(quantities.items(), key=lambda t: t[1])[:3]))