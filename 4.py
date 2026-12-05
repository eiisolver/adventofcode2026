def can_produce(barcode: str, nr_instr: int) -> bool:
    for i in range(nr_instr):
        curr = barcode[i]
        for j in range(i, len(barcode), nr_instr):
            c = barcode[j]
            if curr == "?":
                curr = c
            elif c != "?" and c != curr:
                return False
    return True


def least_nr_instr(barcode: str) -> int:
    for i in range(1, len(barcode) + 1):
        if can_produce(barcode, i):
            return i
    raise ValueError


lines = open("data/4_input.txt", "r").read().splitlines()
part1 = sum(least_nr_instr(barcode) for barcode in lines)
print("Part 1:", part1)

part2 = least_nr_instr("".join(lines))
print("Part 2:", part2)
