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