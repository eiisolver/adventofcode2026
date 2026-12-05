from collections import defaultdict

lines = open("data/1_input.txt", "r").read().splitlines()
ids = [int(line) for line in lines]
id_counts = defaultdict(int)
for id in ids:
    id_counts[id] += 1

pairs = [(count, id) for id, count in id_counts.items()]
pairs.sort(reverse=True)
part1 = pairs[0][1] * pairs[1][1] * pairs[2][1]
print("Part 1:", part1)
part2 = pairs[-1][1] * pairs[-2][1] * pairs[-3][1]
print("Part 2:", part2)
