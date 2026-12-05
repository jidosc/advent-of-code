import math

input = open("2026/day5.txt").read().split()

def mod_number(num, operation):
    o = operation[1:-1]
    if len(o) == 1:
        return int(str(num) + str(o))
    if o[0] == "*":
        return int(num) * int(o[1:])
    if o[0] == "/":
        return math.floor(int(num) / int(o[1]))
    if o == "oct":
        return int(oct(int(num))[2:])
    if o == "bksp":
        if num <= 9:
            return 0
        return int(str(num)[:-1])
    val = o.split("->")
    return int(str(num).replace(str(val[0]), str(val[1])))

numbers = set()
for b in input:
    num = mod_number(0, b)
    for c in input:
        num_2 = mod_number(num, c)
        for d in input:
            num_3 = mod_number(num_2, d)
            numbers.add(num_3)

print(sum(numbers))