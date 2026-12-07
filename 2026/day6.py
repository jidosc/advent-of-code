input = [a.strip() for a in open("2026/day6.txt").readlines()]

connections = {}
for r in input:
    s = r.split("-")
    p = int(s[0])
    q = [int(a) for a in s[1].split(",")]
    if not connections.get(p): connections[p] = set()
    for l in q:
        if not connections.get(l): connections[l] = set()
        connections[l].add(p)
        connections[p].add(l)

maximal = -1

def get_distance(start, end):
    # https://en.wikipedia.org/wiki/Breadth-first_search
    if start == end: return 0
    queue = [start]
    explored = {start}
    parents = {}
    while len(queue) != 0:
        v = queue[0]
        if v == end:
            k = v
            distance = 0
            while k != start:
                k = parents[k]
                distance += 1
            return distance
        queue = queue[1:]
        for w in connections[v]:
            if w not in explored:
                explored.add(w)
                parents[w] = v
                queue.append(w)

# https://cs.stackexchange.com/questions/119854/algorithm-for-finding-mean-center-of-unweighted-graph
distances = {}
smallest = -1
for k, v in connections.items():
    for c in connections:
        distances[c] = max(distances.get(c, 0), get_distance(k, c))
    if smallest == -1: smallest = distances[c]
    else: smallest = min(smallest, distances[c])

for k, v in distances.items():
    if v == smallest:
        print(k)
        break
