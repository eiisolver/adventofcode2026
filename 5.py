import functools
import re


def apply(button: str, value: int) -> int:
    if button == "oct":
        result = int(format(value, "o"))
    elif button == "bksp":
        result = value // 10
    elif button[0] == "*":
        result = value * int(button[1:])
    elif button[0] == "/":
        result = value // int(button[1:])
    elif "->" in button:
        result = int(str(value).replace(button[0], button[-1]))
    else:
        result = 10 * value + int(button)
    if result > 9999:
        result = value
    return result


line = open("data/5_input.txt", "r").read()
buttons = re.findall(r"[\da-z\->*/]+", line)


@functools.cache
def reachable(value: int, n: int) -> set[int]:
    result = {value}
    if n > 0:
        result.update(reachable(value, n - 1))
        for b in buttons:
            v2 = apply(b, value)
            result.update(reachable(v2, n - 1))
    return result


print("Part 1:", sum(reachable(0, 3)))

part2 = 0
for n in range(1, 1000):
    r = sum(reachable(0, n))
    if r == part2:
        break
    part2 = r
print("Part 2:", part2)
