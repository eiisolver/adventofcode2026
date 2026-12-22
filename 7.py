from grid import Pos


class Instr:
    def __init__(self, toks):
        self.name = toks[0]
        self.toks = toks
        if toks[2] == "at":
            self.op = "at"
            self.nrs = [int(s) for s in toks[3].split(",")]
        elif toks[2] == "between":
            self.op = "between"
            self.between = [toks[3], toks[5]]
        elif toks[3] == "from":
            self.op = "from"
            self.nrs = [int(s) for s in toks[2].split(",")]
            self.fr = toks[4]

    def eval(self, instructions: dict) -> list[int]:
        if self.op == "at":
            return self.nrs
        elif self.op == "from":
            if self.toks[4] not in instructions:
                print("Cannot resolve", self.toks[4], "in", self.toks)
            nrs = instructions[self.toks[4]].eval(instructions)
            return [self.nrs[i] + nrs[i] for i in range(2)]
        elif self.op == "between":
            a = instructions[self.toks[3]].eval(instructions)
            b = instructions[self.toks[5]].eval(instructions)
            return [(a[i] + b[i]) / 2 for i in range(2)]


lines = open("data/7_input.txt", "r").read().splitlines()

instructions = dict()
ilist = []
for line in lines:
    toks = line.split()
    # print(line)
    instr = Instr(toks)
    instructions[instr.name] = instr
    ilist.append(instr)
part1 = instructions["SHOVEL"].eval(instructions)
print("Part 1:", part1)
