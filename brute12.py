import re, sys
from collections import deque
import numpy as np
from scipy.ndimage import label

def parse(text):
    rooms = {}
    for m in re.finditer(r'Room "(.)":\s*\n((?:[^\n]+\n?|\n)*?)(?=Room "|\Z)', text):
        blocks = [b.split() for b in m[2].strip().split('\n\n')]
        rooms[m[1]] = (blocks[0], blocks[1])
    return rooms

def names_map(rooms, start, exps):
    m = rooms[start][0]
    for _ in range(exps):
        n = len(m); k = len(rooms[start][0])
        new = [[None]*(n*k) for _ in range(n*k)]
        for r in range(n):
            for c in range(n):
                sub = rooms[m[r][c]][0]
                for i in range(k):
                    for j in range(k):
                        new[r*k+i][c*k+j] = sub[i][j]
        m = new
    return m

def cells(rooms, names):
    k = len(next(iter(rooms.values()))[1])
    n = len(names)
    g = np.zeros((n*k, n*k), dtype=bool)
    tiles = {x: np.array([[ch == '.' for ch in row] for row in rooms[x][1]]) for x in rooms}
    for r in range(n):
        for c in range(n):
            g[r*k:(r+1)*k, c*k:(c+1)*k] = tiles[names[r][c]]
    return g

def lr_dist(g):
    H, W = g.shape
    dist = np.full(g.shape, -1, dtype=np.int64)
    q = deque()
    for r in range(H):
        if g[r, 0]: dist[r, 0] = 0; q.append((r, 0))
    while q:
        r, c = q.popleft()
        if c == W - 1: return dist[r, c]
        for rr, cc in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
            if 0 <= rr < H and 0 <= cc < W and g[rr, cc] and dist[rr, cc] < 0:
                dist[rr, cc] = dist[r, c] + 1; q.append((rr, cc))
    return None

if __name__ == "__main__":
    rooms = parse(open(sys.argv[1]).read())
    print({k: v for k, v in rooms.items()})
    for e in range(int(sys.argv[2])):
        g = cells(rooms, names_map(rooms, 'T', e))
        print(e, g.shape, lr_dist(g))
