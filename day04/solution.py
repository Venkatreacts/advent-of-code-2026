# Advent of Code 2026 - Day 4: Perilous Pier


def works(code, size):
    # check if a pattern of this size can repeat to make the barcode
    pattern = ["?"] * size
    for i in range(len(code)):
        if code[i] == "?":
            continue
        if pattern[i % size] == "?":
            pattern[i % size] = code[i]
        elif pattern[i % size] != code[i]:
            return False
    return True


def shortest(code):
    size = 1
    while not works(code, size):
        size += 1
    return size


def part1(codes):
    total = 0
    for code in codes:
        total += shortest(code)
    return total


# example from the puzzle
example = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]
assert part1(example) == 16
assert shortest("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r") == 16

with open("input.txt") as f:
    codes = f.read().split()

print("Part 1:", part1(codes))
# part 2 - all the lines are actually one big barcode
print("Part 2:", shortest("".join(codes)))
