import heapq
from collections import deque

# read the rooms: name -> (recursive grid of names, mundane grid of walls)
rooms = {}
for part in open("inputs/day12.txt").read().split('Room "')[1:]:
    name = part[0]
    blocks = part.split(":", 1)[1].strip().split("\n\n")
    rooms[name] = (blocks[0].split(), blocks[1].split())

# The full map is way too big (19^10 x 19^10), so for every room type I only remember
# "distance between two open cells on the edge of the block, if you can get from one to
# the other inside the block". Then a bigger block is just a grid of smaller blocks and
# I glue those distances together with Dijkstra. Turns out almost all edge cells are dead
# ends, so these lists stay tiny.


def edge_cells(n, cells):
    return [p for p in cells if p[0] in (0, n - 1) or p[1] in (0, n - 1)]


def small_block(walls):
    n = len(walls)
    free = {(r, c) for r in range(n) for c in range(n) if walls[r][c] == "."}
    dists = {}
    for a in edge_cells(n, free):
        seen = {a: 0}
        q = deque([a])
        while q:
            r, c = q.popleft()
            for p in [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]:
                if p in free and p not in seen:
                    seen[p] = seen[(r, c)] + 1
                    q.append(p)
        for b in edge_cells(n, free):
            if b != a and b in seen:
                dists[(a, b)] = seen[b]
    return n, dists


def big_block(layout, blocks):
    s = blocks[layout[0][0]][0]  # size of one small block
    n = s * len(layout)
    graph = {}
    for R, row in enumerate(layout):
        for C, name in enumerate(row):
            for ((r1, c1), (r2, c2)), d in blocks[name][1].items():
                a = (R * s + r1, C * s + c1)
                b = (R * s + r2, C * s + c2)
                graph.setdefault(a, []).append((b, d))
                graph.setdefault(b, [])
    # stepping from one small block into the next one costs 1
    for (r, c) in graph:
        for p in [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]:
            if p in graph and (p[0] // s, p[1] // s) != (r // s, c // s):
                graph[(r, c)].append((p, 1))
    outside = edge_cells(n, graph)
    dists = {}
    for a in outside:
        best = {a: 0}
        heap = [(0, a)]
        while heap:
            d, x = heapq.heappop(heap)
            if d > best[x]:
                continue
            for y, w in graph[x]:
                if d + w < best.get(y, 10 ** 30):
                    best[y] = d + w
                    heapq.heappush(heap, (d + w, y))
        for b in outside:
            if b != a and b in best:
                dists[(a, b)] = best[b]
    return n, dists


blocks = {name: small_block(rooms[name][1]) for name in rooms}
for _ in range(9):  # room T + 8 expansions = 9 levels above the mundane rooms
    blocks = {name: big_block(rooms[name][0], blocks) for name in rooms}

n, dists = blocks["T"]
print(min(d for ((r1, c1), (r2, c2)), d in dists.items() if c1 == 0 and c2 == n - 1))
