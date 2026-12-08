input = open("2026/day7.txt").readlines()

class Position:
    def __init__(self, x, y):
        self.x = int(x)
        self.y = int(y)

    @staticmethod
    def offset_from(x, y, other):
        return Position(other.x + int(x), other.y + int(y))

    def add(self, x, y):
        return Position(self.x + int(x), self.y + int(y))

    def minus(self, other):
        return Position(self.x - other.x, self.y - other.y)

    def between(self, other):
        return Position((self.x + other.x) // 2, (self.y + other.y) // 2)

    def to_str(self):
        return f"({self.x}, {self.y})"


positions = {}
class Between:
    def __init__(self, key, first, second):
        self.key = key
        self.first = first
        self.second = second

    def resolve(self):
        if positions.get(self.first) and positions.get(self.second):
            positions[self.key] = positions[self.first].between(positions[self.second])
            return True
        return False

    def print(self):
        print(f"{self.key} can be found at {positions.get(self.key).to_str()}")

class At:
    def __init__(self, key, pos):
        self.key = key
        self.pos = pos

    def resolve(self):
        positions[self.key] = self.pos
        return True

    def print(self):
        print(f"{self.key} can be found at {positions.get(self.key).to_str()}")

class From:
    def __init__(self, key, offset_x, offset_y, other):
        self.key = key
        self.offset_x = offset_x
        self.offset_y = offset_y
        self.other = other

    def resolve(self):
        if positions.get(self.other):
            positions[self.key] = positions.get(self.other).add(self.offset_x, self.offset_y)
            return True
        return False

    def print(self):
        print(f"{self.key} can be found at {positions.get(self.key).to_str()}")

class Mirror:
    def __init__(self, key, origin_key, mirror_key):
        self.key = key
        self.origin_key = origin_key
        self.mirror_key = mirror_key

    def resolve(self):
        if positions.get(self.origin_key) and positions.get(self.mirror_key):
            positions[self.key] = positions[self.origin_key].minus(positions[self.mirror_key])
        
    def print(self):
        print(f"{self.key} can be found at {positions.get(self.key).to_str()}")

waiting_operations = []
for line in input:
    q = line.strip().split()
    if q[2] == "at":
        coords = q[3].split(",")
        waiting_operations.append(At(q[0], Position(coords[0], coords[1])))
    elif q[3] == "from":
        coords = q[2].split(",")
        waiting_operations.append(From(q[0], int(coords[0]), int(coords[1]), q[4]))
        waiting_operations.append(From(q[4], -int(coords[0]), -int(coords[1]), q[0]))
    elif q[2] == "between":
        waiting_operations.append(Between(q[0], q[3], q[5]))
        waiting_operations.append(Mirror(q[3], q[0], q[5]))
        waiting_operations.append(Mirror(q[5], q[0], q[3]))

while len(waiting_operations) != 0:
    q = waiting_operations.pop(0)
    if not q.resolve(): waiting_operations.append(q)
    elif q.key == "X": 
        print("Found target")
        q.print()
        break