from queue import Queue

input = open("2026/day6.txt").readlines()
connections: dict[int, set] = {}

for line in input:
    p = line.strip().split("-")
    left = int(p[0])
    rights = set(map(int, p[1].split(",")))
    connections[left] = connections.get(left, set()).union(rights)
    for right in rights:
        if not connections.get(right): connections[right] = {left}
        else: connections[right].add(left)

def get_distance(start, end):
    # https://en.wikipedia.org/wiki/Breadth-first_search
    if start == end: return 0
    upcoming = Queue()
    upcoming.put(start)
    explored = {start}
    parents = {}
    while upcoming.not_empty:
        v = upcoming.get()
        if v == end:
            k = v
            distance = 0
            while k != start:
                k = parents[k]
                distance += 1
            return distance
        for w in connections[v]:
            if w not in explored:
                explored.add(w)
                parents[w] = v
                upcoming.put(w)

def mega_slow_part_one_solution():
    # https://cs.stackexchange.com/questions/119854/algorithm-for-finding-mean-center-of-unweighted-graph
    max_distances = {}
    # choose a small magic number and hopefully it works
    smallest = 40
    for k in filter(lambda d: len(connections[d]) == 4, connections):
        for c in connections:
            max_distances[k] = max(max_distances.get(k, 0), get_distance(k, c))
            if max_distances[k] > smallest: break
        smallest = min(smallest, max_distances[k])

    for k, v in max_distances.items():
        if v == smallest:
            print(k)
            break

def bfs(start, end):
    visited = set()
    parents = {}
    queue = Queue()
    queue.put(start)
    while queue.not_empty:
        v = queue.get()
        if v == end:
            path = []
            k = end
            while k != start:
                path.append(k)
                k = parents[k] 
            path.append(start)
            return path
        for w in connections.get(v):
            if w in visited: continue
            visited.add(w)
            queue.put(w)
            parents[w] = v


def count_steps(path):
    return len(path) - 1

def get_candidates(start, distance):
    candidates = set()
    for i in range(distance + 1):
        candidates.add((start[0] + i, start[1] + distance-i))
        candidates.add((start[0] - i, start[1] -(distance-i)))
        candidates.add((start[0] + i, start[1] -(distance-i)))
        candidates.add((start[0] - i, start[1] + distance-i))
    return candidates

for c in connections:
    if len(connections[c]) == 2:
        print(c)

known = [(47, 30), (29, 59), (56, 35)]
paths = [bfs(1, 2026), bfs(2, 2026), bfs(3, 2026)]
distances = [count_steps(p) for p in paths]
candidates = [get_candidates(known[i], e) for i, e in enumerate(distances)]

trimmed_cand = candidates[0].intersection(candidates[1], candidates[2]) 
print(trimmed_cand)

known_coordinates = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
for c in connections:
    if c in [1, 2, 3]: continue
    paths = [bfs(1, c), bfs(2, c), bfs(3, c)]
    distances = [count_steps(p) for p in paths]
    c_cand = [get_candidates(known[i], e) for i, e in enumerate(distances)]
    trimmed_c_cand = c_cand[0].intersection(c_cand[1], c_cand[2])
    if len(trimmed_c_cand) <= 1:
        known_coordinates[c] = trimmed_c_cand.pop()
        path = bfs(c, 2026)
        dist = count_steps(path)
        cand = get_candidates(known_coordinates[c], dist)
        trimmed_cand = trimmed_cand.intersection(cand)
        if len(trimmed_cand) == 1: break
print(trimmed_cand)

grid = []
for i in range(75):
    row = []
    for j in range(75):
        row.append(".")
    grid.append(row)

i = 1
for x, y in known:
    grid[y][x] = i
    i += 1

for clist in candidates:
    for x, y in clist:
        if x < 0 or y < 0 or x >= 75 or y >= 75: continue
        if (x, y) in trimmed_cand: grid[y][x] = "O"
        else: grid[y][x] = "x"

with open("visual.txt", "w") as f:
    f.writelines([f"{str(row)}\n" for row in grid])

