import heapq
from collections import deque

regions = open("inputs/day10.txt").read().split("\n\n")
MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def bfs(free, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        r, c = q.popleft()
        for dr, dc in MOVES:
            p = (r + dr, c + dc)
            if p in free and p not in dist:
                dist[p] = dist[(r, c)] + 1
                q.append(p)
    return dist


def read(region):
    free, robots, shelters = set(), [], set()
    for r, row in enumerate(region.split()):
        for c, ch in enumerate(row):
            if ch != "#":
                free.add((r, c))
            if ch == "@":
                robots.append((r, c))
            if ch == "S":
                shelters.add((r, c))
    return free, robots, shelters


# In my input every robot is walled off in its own little maze with exactly one shelter,
# so the robots never get in each other's way.

part1 = 1
part2 = 1
for region in regions:
    free, robots, shelters = read(region)

    # distance from every cell to the shelter of its maze
    to_shelter = {}
    for rob in robots:
        maze = bfs(free, rob)
        shelter = [s for s in shelters if s in maze][0]
        to_shelter.update(bfs(free, shelter))

    # part 1 - every robot just walks to its shelter
    part1 *= sum(to_shelter[rob] for rob in robots)

    # part 2 - all robots get the same instruction: A* over the positions of all robots
    # heuristic: the robot that is furthest from its shelter
    start = tuple(robots)
    best = {start: 0}
    heap = [(max(to_shelter[p] for p in start), 0, start)]
    while heap:
        _, steps, state = heapq.heappop(heap)
        if all(p in shelters for p in state):
            part2 *= steps
            break
        if steps > best[state]:
            continue
        for dr, dc in MOVES:
            new = tuple((r + dr, c + dc) if (r + dr, c + dc) in free else (r, c) for r, c in state)
            if new not in best or steps + 1 < best[new]:
                best[new] = steps + 1
                h = max(to_shelter[p] for p in new)
                heapq.heappush(heap, (steps + 1 + h, steps + 1, new))

print(part1)
print(part2)
