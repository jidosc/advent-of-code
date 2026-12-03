input = open("2026/day3.txt").readlines()
tree_grid = [[a for a in b.strip()] for b in input]

def right_corners(row, col):
    corners = []
    for i in range(col + 1, len(tree_grid)):
        if tree_grid[row][i] == "#":
            corners.append((row, i))
    return corners

def find_angles(row, col, width, height):
    angle_steps = []
    for i in range(col, width):
        for j in range(row + 1, height):
            angle_steps.append((j - row, i - col))
    return sorted(angle_steps, key=lambda s: s[0])

def count_rotated_squares():
    squares = 0
    width = len(tree_grid[0])
    height = len(tree_grid)
    for row_i in range(height):
        for col_i in range(width):
            if tree_grid[row_i][col_i] == "#":
                steps = find_angles(row_i, col_i, width, height)
                for y, x in steps:
                    if row_i + y < height and row_i + y >= 0 and col_i + x < width and col_i + x >= 0 and tree_grid[row_i + y][col_i + x] == "#":
                        if row_i + y + x < height and row_i + y + x >= 0 and col_i + x - y < width and col_i + x - y >= 0 and tree_grid[row_i + y + x][col_i + x - y] == "#":
                            if row_i + x < height and row_i + x >= 0 and col_i - y < width and col_i - y >= 0 and tree_grid[row_i + x][col_i - y] == "#":
                                squares += 1
    return squares

def count_regular_squares():
    squares = 0
    for row_i in range(len(tree_grid)):
        for col_i in range(len(tree_grid[row_i])):
            if tree_grid[row_i][col_i] == "#":
                corners = right_corners(row_i, col_i)
                for c in corners:
                    size = c[1] - col_i
                    if row_i + size < len(tree_grid) and tree_grid[row_i + size][col_i] == "#" and tree_grid[row_i + size][c[1]] == "#":
                        squares += 1
    return squares

print(count_regular_squares())
print(count_rotated_squares())