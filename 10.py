from grid import Grid, NESW, Pos
import graph

lines = open("data/10_input.txt", "r").read().splitlines()


def steps_to_shelter(grid, region, start_pos) -> int:
    def neighbours(pos):
        return [n for n in pos.neighbours(NESW.DIRS) if n.at(region) != "#"]

    distances = graph.flood_fill([start_pos], neighbours)
    min_dist = 1000000
    for pos, value in grid.items(region):
        if value == "S" and pos in distances:
            min_dist = min(min_dist, distances[pos])
    return min_dist


regions = []
region = []
for line in lines:
    if line:
        region.append(line)
    else:
        regions.append(region)
        region = []
regions.append(region)
part1 = 1
for region in regions:
    grid = Grid.create(region)
    steps = 0
    for robot in [pos for pos, v in grid.items(region) if v == "@"]:
        steps += steps_to_shelter(grid, region, robot)
    part1 *= steps
print("Part 1:", part1)


class Solver:
    def __init__(self, region):
        self.region = region
        self.grid = Grid.create(region)
        self.nb = dict()
        for pos in self.grid.positions():
            self.nb[pos] = [pos + NESW.DIRS[d] for d in range(4)]
        self.robots = [pos for pos, v in self.grid.items(region) if v == "@"]
        self.shelters = [pos for pos, v in self.grid.items(region) if v == "S"]
        nb_func = lambda pos: [p for p in self.nb[pos] if p.at(self.region) != "#"]
        self.dist = graph.flood_fill(self.shelters, nb_func)
        self.seen_states = dict()

    def move(self, robots, dir) -> tuple[list[Pos], list[int]]:
        new_robots = []
        for r in robots:
            r2 = self.nb[r][dir]
            if r2.at(self.region) == "#":
                new_robots.append(r)
            else:
                new_robots.append(r2)
        new_dist = [self.dist[r] for r in new_robots]
        return (new_robots, new_dist)

    def solve(self, robots: list[Pos], distances: list[int], steps: int):
        max_dist = max(distances)
        if max_dist + steps >= self.best_result:
            # Impossible to improve best result
            return
        key = tuple(r for r in robots)
        if key in self.seen_states:
            if self.seen_states[key] <= steps:
                # We've been here before, within <= steps as current,
                # so impossible to improve best result
                return
        self.seen_states[key] = steps
        if max_dist == 0:
            # Found a solution!
            self.best_result = min(self.best_result, steps)
            return
        next_states = [self.move(robots, dir) for dir in range(4)]
        next_states.sort(key=lambda state: sum(state[1]))
        total_dist = sum(distances)
        for next_robots, next_dist in next_states:
            next_total = sum(next_dist)
            if not any(next_dist[i] - distances[i] <= 0 for i in range(len(next_dist))):
                # Not any robot improved its position
                continue
            self.solve(next_robots, next_dist, steps + 1)
            if next_total <= total_dist - len(robots):
                # All robots improved, cannot do better than this
                break

    def calc_steps(self):
        robots = [pos for pos, v in self.grid.items(self.region) if v == "@"]
        distances = [self.dist[r] for r in robots]
        self.best_result = 100000000
        self.solve(robots, distances, 0)
        return self.best_result


part2 = 1
for region in regions:
    solver = Solver(region)
    steps = solver.calc_steps()
    print("  solved:", steps)
    part2 *= steps
print("Part 2:", part2)
