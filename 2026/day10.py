from dataclasses import dataclass, field
from queue import PriorityQueue

inp = open("2026/day10.txt").readlines()

regions = []

curr_region = []
for line in inp:
    if line.isspace():
        regions.append(curr_region)
        curr_region = []
        continue
    curr_region.append([a for a in line.strip()])
regions.append(curr_region)


def get_neighbors(region, x, y):
    height = len(region)
    width = len(region[0])
    neighbors = []
    if x > 0 and region[y][x - 1] != "#":
        neighbors.append((x - 1, y))
    if y > 0 and region[y - 1][x] != "#":
        neighbors.append((x, y - 1))
    if x + 1 < width and region[y][x + 1] != "#":
        neighbors.append((x + 1, y))
    if y + 1 < height and region[y + 1][x] != "#":
        neighbors.append((x, y + 1))
    return neighbors


def get_robot_coordinates(region):
    robots = []
    for y, row in enumerate(region):
        for x, column in enumerate(row):
            if column == "@":
                robots.append((x, y))
    return robots


def get_bfs_path(region, robot_coord):
    previous = {robot_coord: None}
    visited = {robot_coord}
    next_to_visit = [robot_coord]
    while len(next_to_visit) != 0:
        curr = next_to_visit.pop(0)
        if region[curr[1]][curr[0]] == "S":
            length = 0
            while curr != robot_coord:
                curr = previous[curr]
                length += 1
            return length
        for neigh in get_neighbors(region, curr[0], curr[1]):
            if neigh in visited:
                continue
            previous[neigh] = curr
            visited.add(neigh)
            next_to_visit.append(neigh)


def get_goal_coord(region, robot_coord):
    visited = {robot_coord}
    next_to_visit = [robot_coord]
    while len(next_to_visit) != 0:
        curr = next_to_visit.pop(0)
        if region[curr[1]][curr[0]] == "S":
            return curr
        for neigh in get_neighbors(region, curr[0], curr[1]):
            if neigh in visited:
                continue
            visited.add(neigh)
            next_to_visit.append(neigh)


def pos_after_move(region, pos, move):
    if region[pos[1] + move[1]][pos[0] + move[0]] == "#":
        return pos
    return (pos[0] + move[0], pos[1] + move[1])


def reached_goal(region, robot_pos):
    for robot in robot_pos:
        if region[robot[1]][robot[0]] != "S":
            return False
    return True


def get_bfs_directions(region, robot_coords):
    realities = [(0, robot_coords)]
    previous = [robot_coords]

    while len(realities) != 0:
        curr = realities.pop(0)
        print(curr)
        if reached_goal(region, curr[1]):
            return curr[0]
        for dir in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            nex = [pos_after_move(region, a, dir) for a in curr[1]]
            if nex in previous:
                continue
            previous.append(nex)
            realities.append((curr[0] + 1, nex))


@dataclass(order=True)
class AStarNode:
    cost: int
    coords: list=field(compare=False)
    previous: dataclass=field(compare=False)

    def __init__(self, coords):
        self.coords = coords
        self.previous: AStarNode = None
        self.cost: int = None


def heuristic(goals, from_node):
    return max(
        abs(goals[i][0] - from_node.coords[i][0]) + abs(goals[i][1] - from_node.coords[i][1])
        for i in range(len(from_node.coords))
    )


def get_a_star_directions(region, robot_coords):
    goals = {i: get_goal_coord(region, robot) for i, robot in enumerate(get_robot_coordinates(region))}

    start_node = AStarNode(robot_coords)
    start_node.cost = 0

    waiting = PriorityQueue()
    waiting.put(start_node)
    visited = []

    while not waiting.empty():
        curr: AStarNode = waiting.get()
        if reached_goal(region, curr.coords):
            steps = 0
            while curr.previous != None:
                steps += 1
                curr = curr.previous
            return steps
        for dir in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nex = [pos_after_move(region, a, dir) for a in curr.coords]
            if nex in visited:
                continue
            visited.append(nex)
            node = AStarNode(nex)
            node.cost = curr.cost + 1 + heuristic(goals, node)
            node.previous = curr
            waiting.put(node)

total = 0
for region in regions:
    #    s = 0
    #    for r in get_robot_coordinates(region):
    #        s += get_bfs_path(region, r)
    #    print(s)
    # if total == 0: total = get_bfs_directions(region, get_robot_coordinates(region))
    dist = get_a_star_directions(region, get_robot_coordinates(region))
    print(dist)
    if total == 0:
        total = dist
    else:
        total *= dist
    # else: total *= get_bfs_directions(region, get_robot_coordinates(region))

print(total)
