import sys

import numpy

input = open("2026/day7.txt").readlines()

coefficient_pos = {}
number_of_elements = 0

for line in input:
    q = line.strip().split()
    if not coefficient_pos.get(q[0]): 
        coefficient_pos[q[0]] = number_of_elements
        number_of_elements += 1
    if q[3] == "from" and not coefficient_pos.get(q[4]):
        coefficient_pos[q[4]] = number_of_elements
        number_of_elements += 1
    elif q[2] == "between":
        if not coefficient_pos.get(q[3]):
            coefficient_pos[q[3]] = number_of_elements
            number_of_elements += 1
        if not coefficient_pos.get(q[5]):
            coefficient_pos[q[5]] = number_of_elements
            number_of_elements += 1

BLANK = [0.] * number_of_elements
x_ordinates = [0.] * len(input)
y_ordinates = [0.] * len(input)
all_coefficients = numpy.array([BLANK for x in range(len(input))])

for i, line in enumerate(input):
    coefficients = BLANK.copy()
    q = line.strip().split()
    if q[2] == "at":
        coefficients[coefficient_pos[q[0]]] = 1.
        coords = q[3].split(",")
        x_ordinates[i] = int(coords[0])
        y_ordinates[i] = int(coords[1])
    elif q[3] == "from":
        coefficients[coefficient_pos[q[0]]] = 1.
        coefficients[coefficient_pos[q[4]]] = -1.
        coords = q[2].split(",")
        x_ordinates[i] = int(coords[0])
        y_ordinates[i] = int(coords[1])
    elif q[2] == "between":
        coefficients[coefficient_pos[q[0]]] = 1.
        coefficients[coefficient_pos[q[3]]] = -0.5
        coefficients[coefficient_pos[q[5]]] = -0.5
    all_coefficients[i] = coefficients

x_sol = numpy.linalg.lstsq(all_coefficients, x_ordinates)[0]
y_sol = numpy.linalg.lstsq(all_coefficients, y_ordinates)[0]
print(f"X: {x_sol[coefficient_pos["X"]]}, {y_sol[coefficient_pos["X"]]}")