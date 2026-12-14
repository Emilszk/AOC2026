import re
from fractions import Fraction
from common import read_input

def parse(text):
    eqs = []
    for line in text.splitlines():
        line = line.strip()
        if m := re.fullmatch(r'(\w+) is at (-?\d+),(-?\d+)', line):
            eqs.append(('at', m[1], (Fraction(m[2]), Fraction(m[3]))))
        elif m := re.fullmatch(r'(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)', line):
            eqs.append(('rel', m[1], (int(m[2]), int(m[3])), m[4]))
        elif m := re.fullmatch(r'(\w+) is between (\w+) and (\w+)', line):
            eqs.append(('mid', m[1], m[2], m[3]))
        elif line:
            raise ValueError(line)
    return eqs

def solve(eqs):
    """Treat every line as an equation and propagate in any direction until nothing changes."""
    pos = {}
    def setp(n, v):
        if n in pos:
            assert pos[n] == v, (n, pos[n], v)   # duplicated definitions must agree
            return False
        pos[n] = v; return True
    changed = True
    while changed:
        changed = False
        for e in eqs:
            if e[0] == 'at':
                changed |= setp(e[1], e[2])
            elif e[0] == 'rel':
                _, y, (dx, dy), x = e
                if x in pos: changed |= setp(y, (pos[x][0] + dx, pos[x][1] + dy))
                if y in pos: changed |= setp(x, (pos[y][0] - dx, pos[y][1] - dy))
            else:
                _, z, a, b = e
                if a in pos and b in pos:
                    changed |= setp(z, ((pos[a][0] + pos[b][0]) / 2, (pos[a][1] + pos[b][1]) / 2))
                if z in pos and a in pos:
                    changed |= setp(b, (2 * pos[z][0] - pos[a][0], 2 * pos[z][1] - pos[a][1]))
                if z in pos and b in pos:
                    changed |= setp(a, (2 * pos[z][0] - pos[b][0], 2 * pos[z][1] - pos[b][1]))
    return pos

def fmt(p):
    f = lambda q: str(q.numerator) if q.denominator == 1 else str(float(q))
    return f"{f(p[0])},{f(p[1])}"

def part1(text):
    return fmt(solve(parse(text))["SHOVEL"])

def linear_solve(eqs, target):
    """Exact sparse Gaussian elimination, separately for x and y coordinates.
    Every equation is linear: Y - X = d,  2Z - A - B = 0,  N = c."""
    result = []
    for k in range(2):
        rows = []
        for e in eqs:
            if e[0] == 'at':
                rows.append(({e[1]: Fraction(1)}, Fraction(e[2][k])))
            elif e[0] == 'rel':
                r = {e[1]: Fraction(1)}
                r[e[3]] = r.get(e[3], 0) - 1
                rows.append(({v: c for v, c in r.items() if c}, Fraction(e[2][k])))
            else:
                r = {e[1]: Fraction(2)}
                for v in (e[2], e[3]):
                    r[v] = r.get(v, 0) - 1
                rows.append(({v: c for v, c in r.items() if c}, Fraction(0)))
        pivots = {}  # var -> (row, rhs) with row[var] == 1, var eliminated from all other pivot rows
        for row, rhs in rows:
            row = dict(row)
            for v in list(row):
                if v in pivots and v in row:
                    c = row.pop(v)
                    prow, prhs = pivots[v]
                    for w, cw in prow.items():
                        if w == v: continue
                        nv = row.get(w, 0) - c * cw
                        if nv: row[w] = nv
                        else: row.pop(w, None)
                    rhs -= c * prhs
            # re-run since substitution may introduce pivot vars
            again = True
            while again:
                again = False
                for v in list(row):
                    if v in pivots:
                        again = True
                        c = row.pop(v)
                        prow, prhs = pivots[v]
                        for w, cw in prow.items():
                            if w == v: continue
                            nv = row.get(w, 0) - c * cw
                            if nv: row[w] = nv
                            else: row.pop(w, None)
                        rhs -= c * prhs
            if not row:
                assert rhs == 0, "inconsistent"
                continue
            v = min(row, key=lambda w: (w != target, w))  # any pivot
            c = Fraction(row[v])
            row = {w: Fraction(cw) / c for w, cw in row.items()}
            rhs = rhs / c
            # eliminate v from existing pivots
            for pv, (prow, prhs) in list(pivots.items()):
                if v in prow:
                    c2 = prow.pop(v)
                    for w, cw in row.items():
                        if w == v: continue
                        nv = prow.get(w, 0) - c2 * cw
                        if nv: prow[w] = nv
                        else: prow.pop(w, None)
                    pivots[pv] = (prow, prhs - c2 * rhs)
            pivots[v] = (row, rhs)
        prow, prhs = pivots[target]
        assert len(prow) == 1, f"{target} not determined: depends on {[w for w in prow if w != target][:5]}"
        result.append(prhs)
    return tuple(result)

def part2(text):
    return fmt(linear_solve(parse(text), "X"))

if __name__ == "__main__":
    t = read_input(7)
    print(part1(t)); print(part2(t))
