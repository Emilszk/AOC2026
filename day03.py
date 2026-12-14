from common import read_input

def part1(text):
    rows = [int(l.strip()[::-1].replace('#', '1').replace('.', '0'), 2) for l in text.split()]
    n, w = len(rows), max(len(l.strip()) for l in text.split())
    total = 0
    for d in range(1, max(n, w)):
        for r in range(n - d):
            a = rows[r] & (rows[r] >> d)
            if a:
                total += bin(a & rows[r + d] & (rows[r + d] >> d)).count('1')
    return total

def part2(text):
    """Squares at any rotation. Every square has exactly one directed edge P->Q whose vector
    (dr, dc) has dc > 0, dr >= 0 when walking it with the interior on the left; the other two
    corners are P + rot(v), Q + rot(v) with rot(dr, dc) = (-dc, dr)."""
    import numpy as np
    lines = text.split()
    H, W = len(lines), max(map(len, lines))
    g = np.zeros((H, W), dtype=bool)
    for r, l in enumerate(lines):
        g[r, :len(l)] = [ch == '#' for ch in l]
    def shifted(dr, dc):
        out = np.zeros_like(g)
        r0, r1 = max(0, -dr), min(H, H - dr)
        c0, c1 = max(0, -dc), min(W, W - dc)
        if r0 < r1 and c0 < c1:
            out[r0:r1, c0:c1] = g[r0 + dr:r1 + dr, c0 + dc:c1 + dc]
        return out
    total = 0
    for dc in range(1, max(H, W)):
        for dr in range(0, max(H, W)):
            # corners: P, P+v, P+v+rot(v), P+rot(v); rot(v) = (-dc, dr)
            m = g & shifted(dr, dc)
            if not m.any(): continue
            m &= shifted(dr - dc, dc + dr)
            if not m.any(): continue
            m &= shifted(-dc, dr)
            total += int(m.sum())
    return total

if __name__ == "__main__":
    t = read_input(3)
    print(part1(t)); print(part2(t))
