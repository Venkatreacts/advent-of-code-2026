# Advent of Code 2026 - Day 2: Fulminating Farmland

colors = "roygbv"


def part1(program):
    pos = 0  # robot starts at red
    total = 0
    for c in program:
        target = colors.index(c)
        dist = (target - pos) % 6
        # same color means go all the way to the next one
        if dist == 0:
            dist = 6
        total += dist
        pos = target
    return total


def part2(program):
    # count how many of each color we have
    left = {}
    for c in colors:
        left[c] = program.count(c)

    pos = 0
    total = 0
    for step in range(len(program)):
        # try the furthest move first (6), then 5, 4...
        for dist in range(6, 0, -1):
            c = colors[(pos + dist) % 6]
            if left[c] > 0:
                left[c] -= 1
                total += dist
                pos = (pos + dist) % 6
                break
    return total


# examples from the puzzle
assert part1("obbvb") == 16
assert part1("roygbv") == 11
assert part1("vbgyor") == 30
assert part1("vvvvvv") == 35
assert part2("rybryb") == 32
assert part2("vrvbvg") == 33
assert part2("groovyyoyo") == 55
assert part2("roygbvroygbvroygbv") == 103

with open("input.txt") as f:
    program = f.read().strip()

print("Part 1:", part1(program))
print("Part 2:", part2(program))
