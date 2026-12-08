import math

lines = open("data/8_input.txt", "r").read().splitlines()
info = [line.split()[-1] for line in lines]
seed = info[0]
start = int(info[1])
length = int(info[2])

passwd = seed
for n in range(1, start):
    if len(passwd) >= start + length:
        break
    s = passwd[n - 1 : n + n - 1]
    passwd += s[::-1]

part1 = passwd[start - 1 : start + length - 1]
print("Part 1:", part1)


def calc_nr_steps(seed: str, length: int) -> int:
    """
    Calc nr of steps to reach a password length of at least length
    """
    a = 1
    b = 1
    c = 2 * len(seed) - 2 * length
    d = b * b - 4 * a * c
    root = (-b + math.sqrt(d)) / (2 * a)
    return int(root) + 1


def length_after(seed: str, steps: int) -> int:
    """
    Returns length of password after given nr steps
    """
    return len(seed) + steps * (steps + 1) // 2


def passwd_at(seed: str, n: int) -> str:
    """
    Returns password character at index n
    """
    steps = calc_nr_steps(seed, n)
    length = length_after(seed, steps - 1)
    index = n - length
    prev_index = 2 * steps - index - 2
    # passwd char at n is same as char at prev_index
    if prev_index >= len(seed):
        return passwd_at(seed, prev_index)
    return seed[prev_index]


N = 100000000000000
passwd2 = ""
for n in range(N + start - 1, N + start + length - 1):
    passwd2 += passwd_at(seed, n)
print("Part 2:", passwd2)
