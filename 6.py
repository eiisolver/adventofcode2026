from collections import defaultdict
import copy
import re


def remove_node(graph, node):
    del graph[node]
    for nb in graph.values():
        nb.discard(node)


lines = open("data/6_input.txt", "r").read().splitlines()
graph = defaultdict(set)
for line in lines:
    nrs = [int(x) for x in re.findall(r"\d+", line)]
    for id in nrs[1:]:
        graph[id].add(nrs[0])
        graph[nrs[0]].add(id)

# Part 1
temp_graph = copy.deepcopy(graph)
# Remove borders from the graph until 1 element left
while len(temp_graph) > 1:
    border_nodes = []
    for n, nb in temp_graph.items():
        if len(nb) < 4:
            border_nodes.append(n)
    for n in border_nodes:
        remove_node(temp_graph, n)
part1 = list(temp_graph.keys())[0]
print("Part 1:", part1)

# Part 2
corners = [n for n, nb in graph.items() if len(nb) == 2]

# Start with any corner + its 2 neigbours as first diagonal
origo = corners[0]
diag: set = graph[origo]
nb = list(diag)

# Assign initial coordinates
id_to_coord = dict()
id_to_coord[origo] = (0, 0)
id_to_coord[nb[0]] = (0, 1)
id_to_coord[nb[1]] = (1, 0)

# Work through the grid, 1 diagonal at a time, and assign coords
while diag:
    new_diag = set()
    for n in diag:
        for nb2 in graph[n]:
            if nb2 not in id_to_coord:
                new_diag.add(nb2)

    diag = new_diag
    for n in diag:
        nb = [n2 for n2 in graph[n] if n2 in id_to_coord]
        coords = [id_to_coord[n] for n in nb]
        if len(nb) == 2:
            coord = (max(coords[0][0], coords[1][0]), max(coords[0][1], coords[1][1]))
        elif coords[0][0] == 0:
            coord = (0, coords[0][1] + 1)
        else:
            coord = (coords[0][0] + 1, 0)
        id_to_coord[n] = coord

goal = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
for id in [1, 2, 3, 2026]:
    c = id_to_coord[id]
    # Note: transformation was found manually
    x = 20 + c[1]
    y = 66 - c[0]
    print(id, ":", c, ", translated:", x, y, ", should be:", goal.get(id))
