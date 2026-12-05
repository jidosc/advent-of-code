import re
from math import floor

COLROS = ["r", "v", "o", "g", "b", "y"]


def is_repetition(s: str, patt: str) -> bool:
    if patt == "":
        return False
    patt_i = 0
    for c in s:
        if patt[patt_i] == c or c == "?":
            patt_i = (patt_i + 1) % len(patt)
            continue
        return False
    return True

def part1():
    input = open("2026/day4.txt").readlines()
    sum = 0
    for code in input:
        c = find_shortest_code("", code.strip())
        print(c)
        sum += len(c)
    return sum

def find_shortest_code(prefix, damaged_code):
    while True:
        if is_repetition(damaged_code, prefix):
            return prefix
        if damaged_code[len(prefix)] == "?":
            potential = []
            for c in COLROS:
                potential.append(find_shortest_code(prefix + c, damaged_code))
            potential.sort(key=lambda s: len(s))
            return potential[0]
        prefix += damaged_code[len(prefix)]


def matches(damaged, pattern):
    filled_in = pattern
    for i, c in enumerate(damaged):
        curr = filled_in[i % len(pattern)]
        if curr == "?" and c != "?":
            j = i % len(pattern)
            filled_in = filled_in[:j] + c + filled_in[j+1:]
            continue
        if curr != c and c != "?":
            return False
    return True


def find_shortest_code_2(damaged_code):
    patt = ""
    for c in damaged_code:
        patt += c
        if matches(damaged_code, patt): return len(patt)


def part2():
    input = "".join([a.strip() for a in open("2026/day4.txt")])
    return find_shortest_code_2(input)

#print(part1())
print(part2())