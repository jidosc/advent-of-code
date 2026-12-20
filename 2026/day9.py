import sys

input = open("2026/day9-ex.txt").readlines()

grid = [[a for a in line.strip()] for line in input]

def count_time(g):
    TIMES = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }

    total_time = 0
    for y, row in enumerate(g):
        for x, col in enumerate(row):
            if col == "." or col == "#":
                continue
            total_time += TIMES[col] * (1 + y + x * 1000)
    print(total_time)


def get_neighbors(g, x, y):
    return [
        g[y][x + 1] if len(g[y]) > x + 1 else None,
        g[y + 1][x] if len(g) > y + 1 else None,
        g[y][x - 1] if x - 1 >= 0 else None,
        g[y - 1][x] if y - 1 >= 0 else None,
    ]

def is_def(cell):
    return cell == "J" or cell == "L" or cell == "F" or cell == "7" or cell == "-" or cell == "|"

def write_grid(g):
    with open("grid.txt", "w") as f:
        f.writelines(
            "".join("".join(l)+"\n" for l in g)
        )

def get_def(neighbors):
    r = neighbors[0]
    d = neighbors[1]
    l = neighbors[2]
    u = neighbors[3]

    r_conn = is_def(r) and (r == "J" or r == "7" or r == "-")
    d_conn = is_def(d) and (d == "J" or d == "L" or d == "|")
    l_conn = is_def(l) and (l == "F" or l == "L" or l == "-")
    u_conn = is_def(u) and (u == "F" or u == "7" or u == "|")


    if [r_conn, d_conn, l_conn, u_conn].count(True) >= 3: raise Exception
    if r_conn and d_conn: return "F"
    if r_conn and u_conn: return "L"
    if l_conn and d_conn: return "7"
    if l_conn and u_conn: return "J"
    if l_conn and r_conn: return "-"
    if u_conn and d_conn: return "|"

    r_blocked = r is None or r == "#" or r == "F" or r == "|" or r == "L"
    d_blocked = d is None or d == "#" or d == "F" or d == "-" or d == "7"
    l_blocked = l is None or l == "#" or l == "J" or l == "|" or l == "7"
    u_blocked = u is None or u == "#" or u == "J" or u == "-" or u == "L"

    if [r_blocked, d_blocked, l_blocked, u_blocked].count(True) >= 3: return "."
    if [r_blocked, d_blocked, l_blocked, u_blocked].count(True) < 2: return "."

    if r_blocked and d_blocked: return "J"
    if r_blocked and l_blocked: return "|"
    if r_blocked and u_blocked: return "7"
    if d_blocked and l_blocked: return "L"
    if d_blocked and u_blocked: return "-"
    if l_blocked and u_blocked: return "F"

    raise Exception

def get_potential(neighbors):
    potential = {"J", "L", "F", "7", "-", "|"}

    r = neighbors[0]
    d = neighbors[1]
    l = neighbors[2]
    u = neighbors[3]

    r_conn = is_def(r) and (r == "J" or r == "7" or r == "-")
    d_conn = is_def(d) and (d == "J" or d == "L" or d == "|")
    l_conn = is_def(l) and (l == "F" or l == "L" or l == "-")
    u_conn = is_def(u) and (u == "F" or u == "7" or u == "|")

    r_blocked = r is None or r == "#" or r == "F" or r == "|" or r == "L"
    d_blocked = d is None or d == "#" or d == "F" or d == "-" or d == "7"
    l_blocked = l is None or l == "#" or l == "J" or l == "|" or l == "7"
    u_blocked = u is None or u == "#" or u == "J" or u == "-" or u == "L"

    if [r_conn, d_conn, l_conn, u_conn].count(True) >= 3: return set()
    if [r_blocked, d_blocked, l_blocked, u_blocked].count(True) >= 3: return set()

    forbidden = set()
    if r_blocked: 
        forbidden = forbidden.union({"-", "F", "L"})
    if u_blocked: 
        forbidden = forbidden.union({"|", "J", "L"})
    if d_blocked: 
        forbidden = forbidden.union({"|", "F", "7"})
    if l_blocked: 
        forbidden = forbidden.union({"-", "7", "J"})
    if r_conn:
        forbidden = forbidden.union({"|", "7", "J"})
    if u_conn:
        forbidden = forbidden.union({"-", "7", "F"})
    if d_conn:
        forbidden = forbidden.union({"-", "L", "J"})
    if l_conn:
        forbidden = forbidden.union({"|", "F", "L"})
    return potential.difference(forbidden)


def populate(g):
    made_change = True
    while made_change:
        made_change = False
        for y, row in enumerate(g):
            for x, col in enumerate(row):
                if col != ".": continue
                neigh = get_neighbors(g, x, y)
                if neigh.count(".") >= 3: continue
                defin = get_def(neigh)
                if defin != ".": made_change = True
                grid[y][x] = defin

WIDTH = len(grid[0])
HEIGHT = len(grid)
BLOCKERS = sum([a.count("#") for a in grid])

def get_path(g, x, y):
    last_x = x
    last_y = y
    x_i = x
    y_i = y
    started = False

    path_length = 0
    while (not started) or (x_i != x or y_i != y):
        started = True
        if g[y_i][x_i] == ".": return False
        path_length += 1
        match g[y_i][x_i]:
            case "J":
                if last_x == x_i - 1: 
                    last_x = x_i
                    last_y = y_i
                    y_i -= 1
                else: 
                    last_x = x_i
                    last_y = y_i
                    x_i -= 1
            case "7":
                if last_x == x_i - 1: 
                    last_x = x_i
                    last_y = y_i
                    y_i += 1
                else: 
                    last_x = x_i
                    last_y = y_i
                    x_i -= 1
            case "F":
                if last_x == x_i + 1: 
                    last_x = x_i
                    last_y = y_i
                    y_i += 1
                else: 
                    last_x = x_i
                    last_y = y_i
                    x_i += 1
            case "L":
                if last_x == x_i + 1: 
                    last_x = x_i
                    last_y = y_i
                    y_i -= 1
                else: 
                    last_x = x_i
                    last_y = y_i
                    x_i += 1
            case "-":
                if last_x == x_i - 1: 
                    last_x = x_i
                    x_i += 1
                else: 
                    last_x = x_i
                    last_y = y_i
                    x_i -= 1
            case "|":
                if last_y == y_i - 1: 
                    last_x = x_i
                    last_y = y_i
                    y_i += 1
                else: 
                    last_x = x_i
                    last_y = y_i
                    y_i -= 1
    return path_length + BLOCKERS

def bfs_fill(g):
    potential_grids = [g]
    last = g
    i = 0
    while len(potential_grids) != 0:
        curr = potential_grids.pop(0)
        print(i)
        found = False
        for y in range(i // WIDTH, HEIGHT):
            row = curr[y]
            for x in range(i % WIDTH, WIDTH):
                col = row[x]
                if col != ".": 
                    i += 1
                    continue
                neigh = get_neighbors(curr, x, y)
                potentials = get_potential(neigh)
                for p in potentials:
                    cop = [[b for b in a] for a in curr]
                    cop[y][x] = p
                    path = get_path(cop, x, y)
                    if path != False and path < WIDTH * HEIGHT:
                        continue
                    potential_grids.append(cop)
                found = True
                break
            if found:
                break
    last = curr
    count_time(last)
    write_grid(last)

populate(grid)
bfs_fill(grid)