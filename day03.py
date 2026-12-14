grid = open("inputs/day03.txt").read().split()
trees = set()
for r, row in enumerate(grid):
    for c, ch in enumerate(row):
        if ch == "#":
            trees.add((r, c))

# part 1 - squares with sides parallel to the grid
# take the top-left corner and the size
part1 = 0
for (r, c) in trees:
    for size in range(1, len(grid)):
        if (r, c + size) in trees and (r + size, c) in trees and (r + size, c + size) in trees:
            part1 += 1
print(part1)

# part 2 - squares at any angle
# for a side going from a to b = a + (dr, dc) the other corners are a + (-dc, dr) and b + (-dc, dr).
# only count sides with dc > 0 and dr >= 0, then every square is counted exactly once
part2 = 0
tree_list = list(trees)
for a in tree_list:
    for b in tree_list:
        dr = b[0] - a[0]
        dc = b[1] - a[1]
        if dc > 0 and dr >= 0:
            if (a[0] - dc, a[1] + dr) in trees and (b[0] - dc, b[1] + dr) in trees:
                part2 += 1
print(part2)
