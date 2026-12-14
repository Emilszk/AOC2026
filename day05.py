import re
from common import read_input

def make(btn):
    if btn == 'oct':
        return lambda v: int(oct(v)[2:])
    if btn == 'bksp':
        return lambda v: v // 10
    if btn.startswith('*'):
        a = int(btn[1:]); return lambda v: v * a
    if btn.startswith('/'):
        a = int(btn[1:]); return lambda v: v // a
    if '->' in btn:
        a, b = btn.split('->'); return lambda v: int(str(v).replace(a, b))
    return lambda v: int(btn) if v == 0 else int(str(v) + btn)

def reachable(text, presses=3):
    fs = [make(b.strip()) for b in re.findall(r'\[([^\]]+)\]', text)]
    seen = {0}; frontier = {0}
    for _ in range(presses):
        frontier = {f(v) for v in frontier for f in fs}
        seen |= frontier
    return seen

def part1(text):
    return sum(reachable(text))

def part2(text, limit=9999):
    fs = [make(b.strip()) for b in re.findall(r'\[([^\]]+)\]', text)]
    seen = {0}; stack = [0]
    while stack:
        v = stack.pop()
        for f in fs:
            w = f(v)
            if w <= limit and w not in seen:
                seen.add(w); stack.append(w)
    return sum(seen)

if __name__ == "__main__":
    t = read_input(5)
    print(part1(t)); print(part2(t))
