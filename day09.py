# pip install python-sat   (needed for part 2)
from pysat.solvers import Cadical153

grid = open("inputs/day09.txt").read().split()
H, W = len(grid), len(grid[0])

UP, RIGHT, DOWN, LEFT = 0, 1, 2, 3
STEP = [(-1, 0), (0, 1), (1, 0), (0, -1)]
SHAPES = {"|": {UP, DOWN}, "-": {LEFT, RIGHT}, "F": {RIGHT, DOWN},
          "7": {DOWN, LEFT}, "L": {UP, RIGHT}, "J": {UP, LEFT}}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def neighbour(r, c, d):
    r2, c2 = r + STEP[d][0], c + STEP[d][1]
    if 0 <= r2 < H and 0 <= c2 < W and grid[r2][c2] != "#":
        return (r2, c2)
    return None


def print_time(shape_of):
    return sum(COST[s] * (1 + r + 1000 * c) for (r, c), s in shape_of.items())


# part 1 - keep a list of possible shapes for every damaged tile and cross out
# shapes that can't connect with the neighbours, until nothing changes
options = {}
for r in range(H):
    for c in range(W):
        if grid[r][c] == ".":
            options[(r, c)] = set(SHAPES)
        elif grid[r][c] != "#":
            options[(r, c)] = {grid[r][c]}


def possible(r, c, d, connect):
    # can the neighbour in direction d connect back to us (connect=True) / not connect (False)?
    nb = neighbour(r, c, d)
    if nb is None:
        return not connect
    back = (d + 2) % 4
    return any((back in SHAPES[s]) == connect for s in options[nb])


changed = True
while changed:
    changed = False
    for (r, c), opts in options.items():
        good = {s for s in opts if all(possible(r, c, d, d in SHAPES[s]) for d in range(4))}
        if good != opts:
            options[(r, c)] = good
            changed = True

print(print_time({p: next(iter(o)) for p, o in options.items() if len(o) == 1}))

# part 2 - one big loop through every tile. SAT: one variable per edge between two tiles,
# every tile has exactly 2 edges (or exactly its own 2 edges if it isn't damaged).
# If the answer has several small loops, forbid that loop and solve again.
edge_id = {}


def edge(a, b):
    key = (min(a, b), max(a, b))
    if key not in edge_id:
        edge_id[key] = len(edge_id) + 1
    return edge_id[key]


clauses = []
for (r, c) in options:
    ch = grid[r][c]
    my_edges = []
    for d in range(4):
        nb = neighbour(r, c, d)
        if ch != ".":
            if nb is not None:
                clauses.append([edge((r, c), nb)] if d in SHAPES[ch] else [-edge((r, c), nb)])
        elif nb is not None:
            my_edges.append(edge((r, c), nb))
    if ch == ".":
        e = my_edges
        for i in range(len(e)):              # not 3 at once
            for j in range(i + 1, len(e)):
                for k in range(j + 1, len(e)):
                    clauses.append([-e[i], -e[j], -e[k]])
        for i in range(len(e)):              # at least 2: any len-1 of them has a true one
            clauses.append(e[:i] + e[i + 1:])

solver = Cadical153(bootstrap_with=clauses)
id_edge = {v: k for k, v in edge_id.items()}
while True:
    solver.solve()
    links = {}
    for v in solver.get_model():
        if v > 0:
            a, b = id_edge[v]
            links.setdefault(a, []).append(b)
            links.setdefault(b, []).append(a)
    # find the loops
    loops = []
    seen = set()
    for p in options:
        if p not in seen:
            loop, stack = set(), [p]
            while stack:
                x = stack.pop()
                if x not in loop:
                    loop.add(x)
                    stack.extend(links[x])
            seen |= loop
            loops.append(loop)
    if len(loops) == 1:
        break
    for loop in loops:  # some edge has to leave this loop
        clauses_out = []
        for (r, c) in loop:
            for d in range(4):
                nb = neighbour(r, c, d)
                if nb is not None and nb not in loop:
                    clauses_out.append(edge((r, c), nb))
        solver.add_clause(clauses_out)

shape_of = {}
for (r, c) in options:
    dirs = {d for d in range(4) if neighbour(r, c, d) in links[(r, c)]}
    shape_of[(r, c)] = [s for s in SHAPES if SHAPES[s] == dirs][0]
print(print_time(shape_of))
