from grid import Pos
import numpy as np


class Instruction:
    def __init__(self, toks):
        self.name = toks[0]
        self.toks = toks
        self.vars = [self.name]
        self.pos = None
        self.op = toks[2]
        if toks[2] == "at":
            nrs = [int(s) for s in toks[3].split(",")]
            self.pos = Pos(nrs[0], nrs[1])
        elif toks[2] == "between":
            self.vars.append(toks[3])
            self.vars.append(toks[5])
        elif toks[3] == "from":
            self.op = "from"
            nrs = [int(s) for s in toks[2].split(",")]
            self.pos = Pos(nrs[0], nrs[1])
            self.vars.append(toks[4])

    def to_matrix(self, var_to_index: dict, row, solve_row: bool):
        v1 = var_to_index[self.name]
        result = 0
        if self.pos is not None:
            result = self.pos.row if solve_row else self.pos.col
        if self.op == "at":
            row[v1] = 1
        elif self.op == "from":
            row[v1] = 1
            v2 = var_to_index[self.vars[1]]
            row[v2] = -1
        elif self.op == "between":
            v2 = var_to_index[self.vars[1]]
            v3 = var_to_index[self.vars[2]]
            row[v1] = 2
            row[v2] = -1
            row[v3] = -1

        return result

    def add_dependent_vars(self, variable_set):
        if self.depends_on(variable_set):
            for var in self.vars:
                variable_set.add(var)

    def depends_on(self, variable_set):
        return any(v in variable_set for v in self.vars)

    def __repr__(self):
        return f"Instruction[{self.toks}]"


lines = open("data/7_input.txt", "r").read().splitlines()

instructions = []
for line in lines:
    toks = line.split()
    instr = Instruction(toks)
    instructions.append(instr)

# Calculate which instructions/variables contribute to X
vars = {"X"}
stop = False
while not stop:
    sz = len(vars)
    for instr in instructions:
        instr.add_dependent_vars(vars)
    stop = sz == len(vars)

instructions2 = [instr for instr in instructions if instr.depends_on(vars)]
var_to_index = dict()
for var in vars:
    var_to_index[var] = len(var_to_index)

# Create matrix/vector for linear equation solver
matrix = []
size = len(vars)
for _ in range(size):
    row = size * [0]
    matrix.append(row)

# Solve twice, once for each dimension
for r in (True, False):
    vector = [0 for _ in range(size)]
    for index, instr in enumerate(instructions2):
        v = instr.to_matrix(var_to_index, matrix[index], r)
        vector[index] = v

    x, residuals, rank, s = np.linalg.lstsq(matrix, vector, rcond=None)
    print("X[", r, "]=", round(x[var_to_index["X"]]))
