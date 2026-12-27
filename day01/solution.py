from collections import Counter


def multiply(pairs):
    answer = 1
    for number, count in pairs:
        answer *= number
    return answer


def part1(ids):
    return multiply(Counter(ids).most_common(3))


def part2(ids):
    # most_common() sorts from most to least, so the last 3 are the rarest
    return multiply(Counter(ids).most_common()[-3:])


example = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43,
           76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
assert part1(example) == 186276
assert part2(example) == 193050

if __name__ == "__main__":
    with open("input.txt") as file:
        ids = [int(line) for line in file]
    print("Part 1:", part1(ids))
    print("Part 2:", part2(ids))
