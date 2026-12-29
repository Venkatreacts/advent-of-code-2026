# Advent of Code 2026 - Day 3: Foggy Forest


def part1(grid):
    rows = len(grid)
    cols = len(grid[0])
    count = 0
    # take each tree as the top left corner and try every size
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "#":
                continue
            size = 1
            while r + size < rows and c + size < cols:
                if grid[r][c + size] == "#" and grid[r + size][c] == "#" and grid[r + size][c + size] == "#":
                    count += 1
                size += 1
    return count


def part2(grid):
    trees = []
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == "#":
                trees.append((r, c))
    tree_set = set(trees)

    count = 0
    for r1, c1 in trees:
        for r2, c2 in trees:
            dr = r2 - r1
            dc = c2 - c1
            # every square has 4 sides, only one of them goes right/down like this
            # so each square is counted only once
            if dc > 0 and dr >= 0:
                # turn the side by 90 degrees to get the other 2 corners
                if (r1 + dc, c1 - dr) in tree_set and (r2 + dc, c2 - dr) in tree_set:
                    count += 1
    return count


# examples from the puzzle
example1 = ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]
example2 = ["#...#..", ".......", "..#...#", ".......", "#...#..", ".......", "..#...#"]
example3 = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]
assert part1(example1) == 1
assert part1(example2) == 2
assert part1(example3) == 5
assert part1(["#####"] * 5) == 30

example4 = ["..#....", "....#..", ".#....#", "...#...", "#....#.", "..#....", "....#.."]
assert part2(example1) == 5
assert part2(example4) == 6
assert part2(["#######"] * 7) == 196

with open("input.txt") as f:
    grid = f.read().split()

print("Part 1:", part1(grid))
print("Part 2:", part2(grid))
