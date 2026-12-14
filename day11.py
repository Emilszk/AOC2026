import re
from common import read_input

def run(text, acc):
    for line in text.splitlines():
        line = line.strip()
        if not line: continue
        m = re.fullmatch(r'acc = (acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?', line)
        if not m: raise ValueError(line)
        if m[4]:
            y = int(m[5])
            if not (acc < y if m[4] == '<' else acc > y): continue
        acc = acc + int(m[2]) if m[2] is not None else int(m[3]) - acc
    return acc

def part1(text):
    return run(text, 2026)

def part2(text, target=2026):
    """Walk the program backwards keeping the set of possible accumulator values as disjoint
    integer intervals. The forward map is a function, so the preimages coming from the
    'condition true' and 'condition false' branches never overlap: the answer is the total
    size of the preimage of {target}."""
    INF = 10**40
    prog = []
    for line in text.splitlines():
        line = line.strip()
        if not line: continue
        m = re.fullmatch(r'acc = (acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?', line)
        prog.append(m)
    S = [(target, target)]
    for m in reversed(prog):
        if m[4] is None:
            cond_lo, cond_hi = -INF, INF
        elif m[4] == '<':
            cond_lo, cond_hi = -INF, int(m[5]) - 1
        else:
            cond_lo, cond_hi = int(m[5]) + 1, INF
        new = []
        for lo, hi in S:
            # condition true: u in cond, T(u) in [lo, hi]
            if m[2] is not None:
                a, b = lo - int(m[2]), hi - int(m[2])
            else:
                c = int(m[3]); a, b = c - hi, c - lo
            a, b = max(a, cond_lo), min(b, cond_hi)
            if a <= b: new.append((a, b))
            # condition false: u not in cond, u = v
            if m[4] is not None:
                if m[4] == '<':
                    a, b = max(lo, int(m[5])), hi
                else:
                    a, b = lo, min(hi, int(m[5]))
                if a <= b: new.append((a, b))
        new.sort()
        merged = []
        for a, b in new:
            assert not merged or a > merged[-1][1], "overlap"
            if merged and a == merged[-1][1] + 1:
                merged[-1] = (merged[-1][0], b)
            else:
                merged.append((a, b))
        S = merged
    return sum(b - a + 1 for a, b in S)


if __name__ == "__main__":
    t = read_input(11)
    print(part1(t)); print(part2(t))
