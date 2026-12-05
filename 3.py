from itertools import combinations
from grid import Grid, Pos

lines = open("data/3_input.txt", "r").read().splitlines()

part1 = 0
for row, line in enumerate(lines):
    indices = [i for i, c in enumerate(line) if c == "#"]
    for c1, c2 in combinations(indices, 2):
        row2 = row + c2 - c1
        if row2 < len(lines) and lines[row2][c1] == "#" and lines[row2][c2] == "#":
            part1 += 1

print("Part 1:", part1)

grid = Grid.create(lines)
trees = [p for p in grid.positions() if lines[p.row][p.col] == "#"]

part2 = 0
for t1, t2 in combinations(trees, 2):
    diff = t2 - t1
    dx, dy = diff.col, diff.row
    if dx <= 0 or dy < 0:
        continue
    t3 = Pos(t2.row - dx, t2.col + dy)
    t4 = Pos(t1.row - dx, t1.col + dy)
    if t3 in trees and t4 in trees and t1 != t3 and t1 != t4:
        part2 += 1
print("Part 2:", part2)
