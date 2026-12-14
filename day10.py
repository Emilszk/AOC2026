import heapq
from collections import deque, defaultdict
from itertools import permutations
import numpy as np
from scipy.optimize import linear_sum_assignment
from math import prod
from common import read_input

def parse(region):
    g = [l for l in region.splitlines() if l.strip()]
    free, robots, shelters = set(), [], set()
    for r, row in enumerate(g):
        for c, ch in enumerate(row):
            if ch in '.@S': free.add((r, c))
            if ch == '@': robots.append((r, c))
            if ch == 'S': shelters.add((r, c))
    return free, robots, shelters

def bfs(free, s):
    d = {s: 0}; q = deque([s])
    while q:
        r, c = q.popleft()
        for p in ((r-1, c), (r+1, c), (r, c-1), (r, c+1)):
            if p in free and p not in d:
                d[p] = d[(r, c)] + 1; q.append(p)
    return d

def assignment_lb(free, robots, shelters):
    dists = [bfs(free, r) for r in robots]
    sh = list(shelters)
    best = None
    for perm in permutations(sh, len(robots)):
        tot = sum(dists[i].get(s, 10**9) for i, s in enumerate(perm))
        best = tot if best is None else min(best, tot)
    return best

def exact(free, robots, shelters):
    """A* over joint states (sets of robot positions); heuristic = assignment lower bound."""
    sh = list(shelters)
    sdist = {s: bfs(free, s) for s in sh}  # distance from shelter to any cell
    INF = 10**9
    hcache = {}
    def h(state):
        if state in hcache: return hcache[state]
        M = np.array([[sdist[s].get(p, INF) for s in sh] for p in state], dtype=np.int64)
        r, c = linear_sum_assignment(M)
        best = int(M[r, c].sum())
        best = min(best, INF)
        hcache[state] = best
        return best
    start = tuple(sorted(robots))
    g = {start: 0}
    pq = [(h(start), 0, start)]  # ties: prefer larger g
    while pq:
        f, negc, st = heapq.heappop(pq); cost = -negc
        if cost > g.get(st, INF): continue
        if all(p in shelters for p in st):
            return cost
        occ = set(st)
        for i, (r, c) in enumerate(st):
            for p in ((r-1, c), (r+1, c), (r, c-1), (r, c+1)):
                if p in free and p not in occ:
                    ns = tuple(sorted(st[:i] + (p,) + st[i+1:]))
                    nc = cost + 1
                    if nc < g.get(ns, INF):
                        g[ns] = nc
                        hh = h(ns)
                        if hh < INF:
                            heapq.heappush(pq, (nc + hh, -nc, ns))
    return None

def region_min(region):
    free, robots, shelters = parse(region)
    return exact(free, robots, shelters)

def part1(text):
    return prod(region_min(r) for r in text.split('\n\n') if r.strip())

def broadcast_min(region):
    """Broadcast mode. In the inputs every robot sits alone in its own walled compartment with
    one shelter, so each compartment is a small automaton (cell, direction) -> cell and we need
    the shortest common instruction word that drives every automaton to its shelter.
    A* over the joint state; heuristic = max over pairs of compartments of the exact
    remaining distance for that pair alone (pairs are only ~300 states, solved by reverse BFS)."""
    free, robots, shelters = parse(region)
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    autos = []   # (trans[cell][m] -> cell, start, goal)
    for rb in robots:
        cells = sorted(bfs(free, rb))
        idx = {p: k for k, p in enumerate(cells)}
        goal = [p for p in cells if p in shelters]
        assert len(goal) == 1 and sum(p in idx for p in robots) == 1, "compartments assumption"
        trans = [[idx.get((r + dr, c + dc), k) for dr, dc in moves] for k, (r, c) in enumerate(cells)]
        autos.append((trans, idx[rb], idx[goal[0]]))
    n = len(autos)
    def pair_dist(a, b):
        ta, sa, ga = a; tb, sb, gb = b
        na, nb = len(ta), len(tb)
        rev = defaultdict(list)
        for x in range(na):
            for y in range(nb):
                for m in range(4):
                    rev[(ta[x][m], tb[y][m])].append((x, y))
        D = {(ga, gb): 0}; q = deque([(ga, gb)])
        while q:
            u = q.popleft()
            for v in rev[u]:
                if v not in D:
                    D[v] = D[u] + 1; q.append(v)
        return D
    if n == 1:
        pairs = [((0, 0), pair_dist(autos[0], autos[0]))]
    else:
        pairs = [((a, b), pair_dist(autos[a], autos[b])) for a in range(n) for b in range(a + 1, n)]
    INF = 10**9
    def h(st):
        return max(D.get((st[a], st[b]), INF) for (a, b), D in pairs)
    start = tuple(a[1] for a in autos)
    goal = tuple(a[2] for a in autos)
    g = {start: 0}
    pq = [(h(start), 0, start)]
    trans = [a[0] for a in autos]
    while pq:
        f, cost, st = heapq.heappop(pq)
        if st == goal: return cost
        if cost > g[st]: continue
        for m in range(4):
            ns = tuple(trans[i][st[i]][m] for i in range(n))
            nc = cost + 1
            if nc < g.get(ns, INF):
                hh = h(ns)
                if hh >= INF: continue
                g[ns] = nc
                heapq.heappush(pq, (nc + hh, nc, ns))
    return None

def part2(text):
    return prod(broadcast_min(r) for r in text.split('\n\n') if r.strip())

if __name__ == "__main__":
    t = read_input(10)
    print(part1(t)); print(part2(t))
