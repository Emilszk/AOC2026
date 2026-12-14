colors = "roygbv"
program = open("inputs/day02.txt").read().strip()


def dist(pos, c):
    # how far is the next waypoint with colour c
    return (colors.index(c) - pos - 1) % 6 + 1


# part 1
pos = 0
total = 0
for c in program:
    d = dist(pos, c)
    total += d
    pos = (pos + d) % 6
print(total)

# part 2 - always pick the instruction that moves the furthest
left = {c: program.count(c) for c in colors}
pos = 0
total = 0
for _ in range(len(program)):
    best = max((c for c in colors if left[c] > 0), key=lambda c: dist(pos, c))
    d = dist(pos, best)
    left[best] -= 1
    total += d
    pos = (pos + d) % 6
print(total)
