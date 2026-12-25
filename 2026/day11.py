inp = open("2026/day11.txt").readlines()
import time


def modify_acc(acc, m):
    if m[4] == "acc":
        return int(m[2]) - acc
    elif m[2] == "acc":
        return acc + int(m[4])
    else:
        raise Exception(m)


def get_end(start):
    acc = start
    for line in inp:
        q = line.strip().split(" ")
        if len(q) == 9:
            if (q[7] == "<" and acc < int(q[8])) or (q[7] == ">" and acc > int(q[8])):
                acc = modify_acc(acc, q[:5])
        elif len(q) == 5:
            acc = modify_acc(acc, q)
        else:
            raise Exception(q)
    return acc


def reversed_mod(acc, m):
    if m[4] == "acc":
        return int(m[2]) - acc
    elif m[2] == "acc":
        return acc - int(m[4])
    else:
        raise Exception(m)


"""
Om föregående värde inte uppfyller: lägg till som möjlighet
Om modifierat värde uppfyller: lägg till som möjlighet
"""


class ARange:
    def __init__(self, start, end, size):
        assert start <= end, f"{start}, {end}"
        assert size > 0
        self.start = start
        self.end = end
        self.size = size

    def overlaps(self, other):
        # cases: contains, within, besides on start, besides on end, overlap on start, overlap on end
        return (other.start <= self.end and self.end <= other.end) \
            or (self.start <= other.end and other.end <= self.end) \
            or (other.start <= self.start and self.start <= other.end) \
            or (self.start <= other.start and other.start <= self.end)

    def side_by_side(self, other):
        return (other.end + 1 == self.start) or (self.end + 1 == other.start)

    def merge(self, other):
        assert self.end + 1 == other.start or other.end + 1 == self.start
        assert self.size == other.size
        print(f"Merging {self.to_str()} with {other.to_str()}")
        self.start = min(self.start, other.start)
        self.end = max(self.end, other.end)

    def split_merge(self, other):
        # cases:
        # 1. completely equal in start and end. Then, just add sizes
        # 2. Otherwise, find start and end of intersection
        # 2.1 Add 3 new ranges: first start to intersection start -1, intersection, intersection end + 1 to last end
        print(f"Task to split-merge {self.to_str()} and {other.to_str()}")
        if self.start == other.start and self.end == other.end:
            return [ARange(self.start, self.end, self.size + other.size)]
        elif self.start == other.start:
            if self.end < other.end:
                return [
                    ARange(self.start, self.end, self.size + other.size),
                    ARange(self.end + 1, other.end, other.size),
                ]
            else:
                return [
                    ARange(self.start, other.end, self.size + other.size),
                    ARange(other.end + 1, self.end, self.size),
                ]
        elif self.end == other.end:
            if self.start < other.start:
                return [
                    ARange(self.start, other.start - 1, self.size),
                    ARange(other.start, other.end, self.size + other.size),
                ]
            else:
                return [
                    ARange(other.start, self.start - 1, other.size),
                    ARange(self.start, self.end, self.size + other.size),
                ]
        else:
            if self.start < other.start:
                if self.end < other.end:
                    return [
                        ARange(self.start, other.start - 1, self.size),
                        ARange(other.start, self.end, self.size + other.size),
                        ARange(self.end + 1, other.end, other.size),
                    ]
                else:
                    return [
                        ARange(self.start, other.start - 1, self.size),
                        ARange(other.start, other.end, self.size + other.size),
                        ARange(other.end + 1, self.end, self.size),
                    ]
            else:
                if other.end < self.end:
                    return [
                        ARange(other.start, self.start - 1, other.size),
                        ARange(self.start, other.end, self.size + other.size),
                        ARange(other.end + 1, self.end, self.size),
                    ]
                else:
                    return [
                        ARange(other.start, self.start - 1, other.size),
                        ARange(self.start, self.end, self.size + other.size),
                        ARange(self.end + 1, other.end, other.size),
                    ]

    def length(self):
        return self.end - self.start + 1

    def add(self, constant):
        self.start += constant
        self.end += constant

    def to_str(self):
        return f"<{self.start}-{self.end}> ({self.size})"


def test_range():
    range1 = ARange(0, 7)
    range2 = ARange(1, 3)
    range3 = ARange(-1, 9)
    range4 = ARange(-4, -1)
    range5 = ARange(-4, -2)
    range6 = ARange(-3, 2)
    range7 = ARange(5, 9)
    range8 = ARange(7, 7)
    range9 = ARange(8, 10)
    range10 = ARange(9, 10)

    assert range1.overlaps(range2)
    assert range1.overlaps(range3)
    assert range1.overlaps(range4)
    assert not range1.overlaps(range5)
    assert range1.overlaps(range6)
    assert range1.overlaps(range7)
    assert range1.overlaps(range8)
    assert range1.overlaps(range9)
    assert not range1.overlaps(range10)

"""            if q[4] == "acc":
                B = int(q[2])
                for p in potentials:
                    mod_potentials.append(ARange(B - p.end, B - p.start, p.size))
            elif q[2] == "acc":
                B = int(q[4])
                for p in potentials:
                    mod_potentials.append(ARange(p.start + B, p.end + B, p.size))
            else:
                raise Exception(p, q)"""

def get_ranges():
    ranges = [ARange(-10000000000000000, 10000000000000000, 1)]

    for line in inp:
        mod_ranges = []
        q = line.strip().split(" ")
        if len(q) == 9:
            pass
        elif len(q) == 5:
            for rang in ranges:
                if q[2] == "acc":
                    A = int(q[4])
                    mod_ranges.append(ARange(rang.start + A, rang.end + A, rang.size))
        else: raise ValueError(q)

def get_potential_values():
    potentials = [ARange(-10000000000000000, 10000000000000000, 1)]

    round = 1
    for line in inp:
        mod_potentials = []

        q = line.strip().split(" ")
        start = time.time()
        if len(q) == 9:
            if q[4] == "acc":
                B = int(q[2])
                C = int(q[8])
                if q[7] == "<":
                    for p in potentials:
                        if p.start >= C:
                            mod_potentials.append(p)
                        elif p.end < C:
                            mod_potentials.append(
                                ARange(B - p.end, B - p.start, p.size)
                            )
                        elif p.start < C and p.end >= C:
                            # split in two
                            mod_potentials.append(
                                ARange(B - (C - 1), B - p.start, p.size)
                            )
                            mod_potentials.append(ARange(C, p.end, p.size))
                        else:
                            raise Exception
                elif q[7] == ">":
                    for p in potentials:
                        if p.end <= C:
                            mod_potentials.append(p)
                        elif p.start > C:
                            mod_potentials.append(
                                ARange(B - p.end, B - p.start, p.size)
                            )
                        else:
                            mod_potentials.append(ARange(p.start, C, p.size))
                            mod_potentials.append(
                                ARange(B - p.end, B - (C + 1), p.size)
                            )
            elif q[2] == "acc":
                B = int(q[4])
                C = int(q[8])
                for p in potentials:
                    if (q[7] == "<" and p.end < C) or (q[7] == ">" and p.start > C):
                        mod_potentials.append(ARange(p.start + B, p.end + B, p.size))
                    elif (q[7] == "<" and p.start >= C) or (q[7] == ">" and p.end <= C):
                        mod_potentials.append(p)
                    elif q[7] == "<":
                        mod_potentials.append(ARange(p.start + B, (C - 1) + B, p.size))
                        mod_potentials.append(ARange(C, p.end, p.size))
                    elif q[7] == ">":
                        mod_potentials.append(ARange(p.start, C, p.size))
                        mod_potentials.append(ARange(C + 1 + B, p.end + B, p.size))
                    else:
                        raise Exception
            else:
                raise Exception(p, q)
        elif len(q) == 5:
            if q[4] == "acc":
                B = int(q[2])
                for p in potentials:
                    mod_potentials.append(ARange(B - p.end, B - p.start, p.size))
            elif q[2] == "acc":
                B = int(q[4])
                for p in potentials:
                    mod_potentials.append(ARange(p.start + B, p.end + B, p.size))
            else:
                raise Exception(p, q)
        else:
            raise Exception(q)
        print(f"Modifying ranges took {time.time() - start}")

        start = time.time()
        potentials = sorted(mod_potentials, key=lambda p: p.start)
        i = 0
        while i < len(potentials) - 1:
            if (
                potentials[i].side_by_side(potentials[i + 1])
                and potentials[i].size == potentials[i + 1].size
            ):
                potentials[i].merge(potentials.pop(i+1))
            elif potentials[i].overlaps(potentials[i+1]):
                pot = potentials.pop(i).split_merge(potentials.pop(i))
                print([a.to_str() for a in pot])
                potentials.extend(pot)
                potentials.sort(key=lambda p: p.start)
                i = 0
            else:
                i += 1
        print(f"Merging ranges took {time.time() - start}")
        print(f"Round {round} done, currently {len(potentials)} ranges active.")
        round += 1

    return potentials


ranges = get_potential_values()
total = 0
for i in ranges:
    print(f"{i.start}-{i.end}, total {i.size} values")
    total += i.length()
print(f"{len(ranges)} ranges, total of {total} values")
