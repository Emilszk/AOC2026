import re, heapq
from collections import deque, defaultdict
from common import read_input

def parse(text):
    rooms = {}
    for m in re.finditer(r'Room "(.)":\s*\n(.*?)(?=Room "|\Z)', text, re.S):
        blocks = [b.split() for b in m[2].strip().split('\n\n') if b.strip()]
        rooms[m[1]] = (blocks[0], blocks[1])
    return rooms

def border_cells(n):
    return {(r, c) for r in range(n) for c in range(n) if r in (0, n-1) or c in (0, n-1)}

def mundane_summary(tile):
    """distances between all pairs of open border cells of a mundane tile that are connected"""
    n = len(tile)
    free = {(r, c) for r in range(n) for c in range(n) if tile[r][c] == '.'}
    ports = sorted(free & border_cells(n))
    summ = {}
    for p in ports:
        d = {p: 0}; q = deque([p])
        while q:
            r, c = q.popleft()
            for nb in ((r-1, c), (r+1, c), (r, c-1), (r, c+1)):
                if nb in free and nb not in d:
                    d[nb] = d[(r, c)] + 1; q.append(nb)
        for p2 in ports:
            if p2 != p and p2 in d:
                summ[(p, p2)] = d[p2]
    return n, summ

def compose(grid, subs):
    """grid: k x k of room names; subs: name -> (size, summary). Returns (size, summary)."""
    k = len(grid)
    s = subs[grid[0][0]][0]
    N = s * k
    adj = defaultdict(list)
    nodes = set()
    for R in range(k):
        for C in range(k):
            _, summ = subs[grid[R][C]]
            for ((r1, c1), (r2, c2)), d in summ.items():
                a = (R*s + r1, C*s + c1); b = (R*s + r2, C*s + c2)
                adj[a].append((b, d)); nodes.add(a); nodes.add(b)
    for (r, c) in nodes:   # crossings between neighbouring sub-blocks
        for nb in ((r-1, c), (r+1, c), (r, c-1), (r, c+1)):
            if nb in nodes and (nb[0] // s, nb[1] // s) != (r // s, c // s):
                adj[(r, c)].append((nb, 1))
    outer = [p for p in nodes if p[0] in (0, N-1) or p[1] in (0, N-1)]
    outer_set = set(outer)
    summ = {}
    for src in outer:
        dist = {src: 0}; pq = [(0, src)]
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]: continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist.get(v, 1 << 62):
                    dist[v] = nd; heapq.heappush(pq, (nd, v))
        for t in outer:
            if t != src and t in dist:
                summ[(src, t)] = dist[t]
    return N, summ

def summaries(rooms, levels):
    cur = {x: mundane_summary(rooms[x][1]) for x in rooms}
    for _ in range(levels):
        cur = {x: compose(rooms[x][0], cur) for x in rooms}
    return cur

def left_right(rooms, start='T', expansions=8):
    # the map is room `start` in recursive mode, expanded `expansions` more times, then mundane
    S = summaries(rooms, expansions + 1)
    N, summ = S[start]
    best = None
    for ((r1, c1), (r2, c2)), d in summ.items():
        if c1 == 0 and c2 == N - 1:
            best = d if best is None else min(best, d)
    return best

def part1(text):
    return left_right(parse(text))

if __name__ == "__main__":
    print(part1(read_input(12)))
    print("część 2: gwiazdka za ukończenie wszystkich dni")
