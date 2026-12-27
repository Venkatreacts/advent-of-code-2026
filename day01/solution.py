# Advent of Code 2026 - Day 1: Dusty Shed

def solve(ids):
    # count how many times each id comes
    count = {}
    for i in ids:
        if i in count:
            count[i] += 1
        else:
            count[i] = 1

    # sort ids by their count, highest first
    ranked = sorted(count, key=count.get, reverse=True)

    # part 1 - top 3 ids, part 2 - last 3 ids
    part1 = ranked[0] * ranked[1] * ranked[2]
    part2 = ranked[-1] * ranked[-2] * ranked[-3]
    return part1, part2


# check with the example from the puzzle first
example = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43,
           76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
assert solve(example) == (186276, 193050)

# now the real input
ids = []
with open("input.txt") as f:
    for line in f:
        ids.append(int(line))

part1, part2 = solve(ids)
print("Part 1:", part1)
print("Part 2:", part2)
