from collections import defaultdict, deque
from common import read_input

def graph(text):
    g = defaultdict(set)
    for line in text.splitlines():
        if '-' not in line: continue
        a, rest = line.strip().split('-', 1)
        for b in rest.split(','):
            g[a].add(b.strip()); g[b.strip()].add(a)
    return g

def bfs(g, s):
    d = {s: 0}; q = deque([s])
    while q:
        u = q.popleft()
        for v in g[u]:
            if v not in d:
                d[v] = d[u] + 1; q.append(v)
    return d

def part1(text):
    g = graph(text)
    corners = [v for v in g if len(g[v]) == 2]
    assert len(corners) == 4, len(corners)
    ds = [bfs(g, c) for c in corners]
    side = max(ds[0].values()) // 2  # N-1
    mid = [v for v in g if all(d[v] == side for d in ds)]
    assert len(mid) == 1, mid
    return mid[0]

def grid_positions(g):
    """(row, col) of every light, with one corner at (0, 0)."""
    corners = [v for v in g if len(g[v]) == 2]
    d0 = bfs(g, corners[0])
    side = max(d0.values()) // 2          # N - 1
    c1 = next(c for c in corners[1:] if d0[c] == side)   # corner sharing an edge with c0
    d1 = bfs(g, c1)
    pos = {}
    for v in g:
        col = (d0[v] - d1[v] + side) // 2
        pos[v] = (d0[v] - col, col)
    return pos

def part2(text, anchors=(("1", (47, 30)), ("2", (29, 59)), ("3", (56, 35))), target="2026"):
    from fractions import Fraction
    pos = grid_positions(graph(text))
    (i1, t1), (i2, t2), (i3, t3) = anchors
    g1, g2, g3 = pos[i1], pos[i2], pos[i3]
    # solve t - t1 = M (g - g1) for the 2x2 matrix M
    a, b = g2[0] - g1[0], g3[0] - g1[0]
    c, d = g2[1] - g1[1], g3[1] - g1[1]
    det = a * d - b * c
    assert det != 0
    inv = [[Fraction(d, det), Fraction(-b, det)], [Fraction(-c, det), Fraction(a, det)]]
    T = [[t2[0] - t1[0], t3[0] - t1[0]], [t2[1] - t1[1], t3[1] - t1[1]]]
    M = [[sum(T[r][k] * inv[k][cc] for k in range(2)) for cc in range(2)] for r in range(2)]
    gt = pos[target]
    x = t1[0] + M[0][0] * (gt[0] - g1[0]) + M[0][1] * (gt[1] - g1[1])
    y = t1[1] + M[1][0] * (gt[0] - g1[0]) + M[1][1] * (gt[1] - g1[1])
    assert x.denominator == 1 and y.denominator == 1, (M, x, y)
    return f"{x},{y}"

if __name__ == "__main__":
    t = read_input(6)
    print(part1(t)); print(part2(t))
