def calc_dist(prog):
    waypoints = (1 + len(prog)) * "roygbv"
    index = 0
    for c in prog:
        index += waypoints[index + 1 :].find(c) + 1
    return index


prog = open("data/2_input.txt", "r").read().splitlines()[0]
print("Part 1:", calc_dist(prog))

prog2 = ""
reps = 0
for c in "rvbgyo":
    count = prog.count(c)
    if count > 0:
        prog2 += c
        reps += count - 1
print("Part 2:", calc_dist(prog2) + 6 * reps)
