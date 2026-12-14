from collections import defaultdict
from common import read_input
# directions: 0=up 1=right 2=down 3=left
SHAPES = {'|': {0, 2}, '-': {1, 3}, 'F': {1, 2}, '7': {2, 3}, 'L': {0, 1}, 'J': {0, 3}}
COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
D = [(-1, 0), (0, 1), (1, 0), (0, -1)]

def solve(grid):
    H, W = len(grid), len(grid[0])
    cand = {}
    for r in range(H):
        for c in range(W):
            ch = grid[r][c]
            if ch == '#': continue
            cand[(r, c)] = set(SHAPES) if ch == '.' else {ch}
    def nb_can(p, d, want):  # can neighbour in dir d have connection-back == want?
        q = (p[0] + D[d][0], p[1] + D[d][1])
        if q not in cand:
            return not want
        back = (d + 2) % 4
        return any((back in SHAPES[s]) == want for s in cand[q])
    changed = True
    while changed:
        changed = False
        for p, cs in cand.items():
            if len(cs) == 1 and grid[p[0]][p[1]] != '.': continue
            new = {s for s in cs if all(nb_can(p, d, d in SHAPES[s]) for d in range(4))}
            if new != cs:
                assert new, p
                cand[p] = new; changed = True
    out = [list(row) for row in grid]
    total = 0
    for (r, c), cs in cand.items():
        if len(cs) == 1:
            s = next(iter(cs)); out[r][c] = s
            total += COST[s] * (1 + r + 1000 * c)
    return total, [''.join(r) for r in out]

def part1(text):
    return solve([l for l in text.splitlines() if l.strip()])[0]

def full_loop(grid):
    """Every non-# tile becomes a trace and all traces form one closed loop.
    SAT model: one boolean per edge between neighbouring open tiles; each tile has exactly the
    two edges of its shape (fixed tiles) or exactly two edges (damaged tiles). Sub-loops are
    cut away lazily: whenever the solution splits into several cycles, add a clause saying
    some edge must leave one of them."""
    from pysat.solvers import Cadical153
    from itertools import combinations
    H, W = len(grid), len(grid[0])
    open_ = {(r, c) for r in range(H) for c in range(W) if grid[r][c] != '#'}
    var = {}
    def e(p, q):
        k = (p, q) if p < q else (q, p)
        if k not in var: var[k] = len(var) + 1
        return var[k]
    clauses = []
    for p in open_:
        inc = []   # (direction, var or None if impossible)
        for d, (dr, dc) in enumerate(D):
            q = (p[0] + dr, p[1] + dc)
            inc.append((d, e(p, q) if q in open_ else None))
        ch = grid[p[0]][p[1]]
        if ch != '.':
            for d, v in inc:
                want = d in SHAPES[ch]
                if v is None:
                    assert not want, (p, ch)
                else:
                    clauses.append([v] if want else [-v])
        else:
            vs = [v for _, v in inc if v is not None]
            # exactly two of vs
            for a, b, c in combinations(vs, 3):
                clauses.append([-a, -b, -c])
            for skip in combinations(vs, len(vs) - 1):       # at least 2: any n-1 contain one
                clauses.append(list(skip))
            if len(vs) < 2:
                clauses.append([])
    inv = {v: k for k, v in var.items()}
    with Cadical153(bootstrap_with=clauses) as S:
        while True:
            assert S.solve(), "no loop"
            on = [inv[v] for v in S.get_model() if v > 0]
            adj = defaultdict(list)
            for p, q in on:
                adj[p].append(q); adj[q].append(p)
            seen, comps = set(), []
            for p in open_:
                if p in seen: continue
                comp, stack = set(), [p]
                while stack:
                    u = stack.pop()
                    if u in comp: continue
                    comp.add(u); stack.extend(adj[u])
                seen |= comp; comps.append(comp)
            if len(comps) == 1:
                break
            for comp in comps:
                cut = [var[k] for k in ((min(p, q), max(p, q)) for p in comp
                       for q in ((p[0]+dr, p[1]+dc) for dr, dc in D) if q in open_ and q not in comp)]
                S.add_clause(cut)
    shape_of = {frozenset(v): k for k, v in SHAPES.items()}
    total, out = 0, [list(r) for r in grid]
    for p in open_:
        dirs = frozenset(d for d, (dr, dc) in enumerate(D) if (p[0]+dr, p[1]+dc) in adj[p])
        ch = shape_of[dirs]
        out[p[0]][p[1]] = ch
        total += COST[ch] * (1 + p[0] + 1000 * p[1])
    return total, [''.join(r) for r in out]

def part2(text):
    return full_loop([l for l in text.splitlines() if l.strip()])[0]

if __name__ == "__main__":
    t = read_input(9)
    print(part1(t)); print(part2(t))
